import json
import sqlite3
import sys
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import services
import vocab_ui


@pytest.fixture
def local_db(monkeypatch, tmp_path):
    path = tmp_path / "accounts.db"
    monkeypatch.setattr(services, "SQLITE_DB_PATH", path)
    monkeypatch.setattr(services, "SUPABASE_URL", "")
    monkeypatch.setattr(services, "SUPABASE_KEY", "")
    return path


@pytest.mark.parametrize("size", [499, 500, 501, 1500])
def test_large_notebook_survives_reopening_legacy_sqlite(local_db, monkeypatch, size):
    with sqlite3.connect(local_db) as conn:
        conn.execute("CREATE TABLE am_users (username TEXT PRIMARY KEY, payload TEXT NOT NULL, updated_at TEXT NOT NULL)")
        legacy = {"vocab_notebook": [{"ru_accent": "кора́бль", "vi": "tàu", "level": 2, "next_review": "2026-12-10"}]}
        conn.execute("INSERT INTO am_users VALUES (?, ?, ?)", ("learner", json.dumps(legacy), "2026-12-06"))

    monkeypatch.setattr(services.st, "session_state", {"auth_username": "learner"})
    cards = [{"ru_accent": f"сло́во {i}", "vi": "từ"} for i in range(size - 1)]
    assert services.add_vocab_items_to_notebook(cards) == size - 1
    restored = services.db_get_user("learner")["vocab_notebook"]
    assert len(restored) == size
    assert restored[-1] == legacy["vocab_notebook"][0]


def test_stale_learning_session_keeps_other_writes_and_password_reset(local_db, monkeypatch):
    assert services.db_create_user("learner", {"password_hash": "old", "token_version": 1})
    stale_browser = {"auth_username": "learner", "saved_vocab_notebook": []}
    monkeypatch.setattr(services.st, "session_state", {"auth_username": "learner"})
    assert services.add_vocab_items_to_notebook([{"ru_accent": "кора́бль", "vi": "tàu"}]) == 1

    def reset(payload):
        payload["password_hash"] = "new"
        services.revoke_account_sessions(payload)

    assert services.db_mutate_user("learner", reset)
    monkeypatch.setattr(services.st, "session_state", stale_browser)
    entry = {"full_source": "Привет"}
    assert services.save_translation_history(entry)
    result = services.db_get_user("learner")
    assert result["vocab_notebook"][0]["ru_accent"] == "кора́бль"
    assert result["translation_history"] == [entry]
    assert (result["password_hash"], result["token_version"]) == ("new", 2)


def test_concurrent_retries_roll_up_once_per_quiz_answer(local_db):
    assert services.db_create_user("learner", {})
    day = "2026-12-06"

    def answer(operation_id):
        return services.db_mutate_user(
            "learner", lambda payload: services._increase_study_activity(payload, 1, day),
            operation_id=operation_id,
        )

    with ThreadPoolExecutor(max_workers=4) as workers:
        assert all(workers.map(answer, ["quiz-a", "quiz-b", "quiz-a", "quiz-b"]))
    assert services.db_get_user("learner")["study_log"] == {day: 2}


def test_deleted_card_is_not_recreated_by_stale_review(local_db, monkeypatch):
    card = {"ru_accent": "кора́бль", "vi": "tàu"}
    assert services.db_create_user("learner", {"vocab_notebook": [card]})
    stale_browser = {"auth_username": "learner", "saved_vocab_notebook": [card]}
    monkeypatch.setattr(services.st, "session_state", {"auth_username": "learner"})
    assert services.update_notebook_item(card["ru_accent"])
    monkeypatch.setattr(services.st, "session_state", stale_browser)
    assert not services.rate_vocab_card(card, 2)
    assert stale_browser["saved_vocab_notebook"] == []
    account = services.db_get_user("learner")
    assert not account["vocab_notebook"]
    assert not account.get("study_log")


def test_cloud_reapplies_change_on_conflict_and_recovers_lost_response(monkeypatch):
    monkeypatch.setattr(services, "SUPABASE_URL", "https://supabase.invalid")
    monkeypatch.setattr(services, "SUPABASE_KEY", "test")
    row = {"payload": {"vocab_notebook": []}, "sync_revision": 4}
    receipts = set()
    attempts = []

    def fake_postgrest(path, data=None):
        if path.startswith("am_users?"):
            return [deepcopy(row)]
        assert path == "rpc/am_commit_account"
        op = data["p_operation_id"]
        attempts.append((op, data["p_expected_revision"]))
        if len(attempts) == 1:
            row["payload"]["vocab_notebook"] = [{"ru_accent": "кора́бль"}]
            row["sync_revision"] += 1
            return "conflict"
        if op in receipts:
            return "applied"
        assert data["p_expected_revision"] == row["sync_revision"]
        row["payload"] = data["p_payload"]
        row["sync_revision"] += 1
        receipts.add(op)
        raise TimeoutError("lost response after commit")

    monkeypatch.setattr(services, "_supabase_json", fake_postgrest)
    latest = services.db_mutate_user(
        "learner", lambda payload: services._increase_study_activity(payload, 1, "2026-12-06"),
        operation_id="quiz-a",
    )
    assert attempts == [("quiz-a", 4), ("quiz-a", 5), ("quiz-a", 6)]
    assert latest["vocab_notebook"] == [{"ru_accent": "кора́бль"}]
    assert latest["study_log"] == {"2026-12-06": 1}


def test_quiz_persists_before_session_ends_and_retry_does_not_count_twice(local_db, monkeypatch):
    assert services.db_create_user("learner", {"vocab_notebook": [], "study_log": {}})
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=15)
    at.session_state["auth_username"] = "learner"
    at.run()
    at.radio(key="vocab_mode_pills").set_value("Trắc nghiệm").run()
    original_record = vocab_ui.record_study_activity
    attempts = []

    def lose_first_ack(operation_id, day):
        attempts.append((operation_id, day))
        saved = original_record(operation_id, day)
        return saved and len(attempts) > 1

    monkeypatch.setattr(vocab_ui, "record_study_activity", lose_first_ack)
    at.button(key="quiz_opt_0").click().run()
    assert not at.exception
    assert sum(services.db_get_user("learner")["study_log"].values()) == 1
    assert any("chưa được lưu" in warning.value for warning in at.warning)
    at.button(key="retry_quiz_activity").click().run()
    assert not at.exception
    assert not at.session_state["pending_quiz_activity"]
    assert len(attempts) == 2 and attempts[0] == attempts[1]
    assert sum(services.db_get_user("learner")["study_log"].values()) == 1


def test_registration_logout_and_login_use_saved_account(local_db, monkeypatch):
    monkeypatch.setattr(services, "FORMSPREE_ENDPOINT", "")
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=15).run()
    next(radio for radio in at.radio if radio.label == "Chế độ tài khoản").set_value("Đăng ký mới").run()
    fields = {
        "Tên đăng nhập (không dấu)": "learner",
        "Mật khẩu (tối thiểu 8 ký tự)": "local-test-password",
        "Họ và tên": "Người học thử",
        "Trường theo học": "Trường thử nghiệm",
    }
    for key, value in fields.items():
        next(field for field in at.text_input if field.label == key).set_value(value)
    next(check for check in at.checkbox if check.label == "Ghi nhớ đăng nhập trên thiết bị này").set_value(False)
    next(button for button in at.button if button.label == "Tạo tài khoản").click().run()
    assert not at.exception
    assert services.db_get_user("learner")["login_count"] == 1

    next(button for button in at.button if button.label == "Đăng xuất").click().run()
    assert not at.exception
    assert at.session_state["auth_username"] == ""
    assert services.db_get_user("learner")["token_version"] == 2

    next(radio for radio in at.radio if radio.label == "Chế độ tài khoản").set_value("Đăng nhập").run()
    next(field for field in at.text_input if field.label == "Tên đăng nhập / Email").set_value("learner")
    next(field for field in at.text_input if field.label == "Mật khẩu").set_value("local-test-password")
    next(check for check in at.checkbox if check.label == "Ghi nhớ đăng nhập trên thiết bị này").set_value(False)
    next(button for button in at.button if button.label == "Đăng nhập & Đồng bộ").click().run()
    assert not at.exception
    assert at.session_state["auth_username"] == "learner"
    assert services.db_get_user("learner")["login_count"] == 2
