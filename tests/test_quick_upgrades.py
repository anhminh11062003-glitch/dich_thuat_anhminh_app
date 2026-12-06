"""Kiểm thử gói nâng cấp nhanh 5 điểm ưu tiên cao."""
import io
import sys
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import services
import ui_components
import vocab_ui


def test_srs_status_labels_cover_all_levels():
    assert vocab_ui._srs_status_label(None) == "Từ mới"
    for lvl in range(len(services.REVIEW_INTERVAL_DAYS) + 1):
        label = vocab_ui._srs_status_label({"level": lvl})
        assert label and isinstance(label, str)
    # Mức cao hơn vẫn có nhãn hợp lệ, không trả chuỗi rỗng
    assert vocab_ui._srs_status_label({"level": 99}) == "Nằm lòng"


def test_render_tts_audio_uses_autoplay_and_falls_back(monkeypatch):
    calls = []

    def fake_audio_new(data, format="audio/mp3", autoplay=False):
        calls.append((data, format, autoplay))

    monkeypatch.setattr(ui_components.st, "audio", fake_audio_new)
    ui_components.render_tts_audio(b"mp3data")
    assert calls == [(b"mp3data", "audio/mp3", True)]

    calls.clear()
    ui_components.render_tts_audio(b"")
    assert calls == []

    def fake_audio_old(data, format="audio/mp3"):
        calls.append((data, format))

    monkeypatch.setattr(ui_components.st, "audio", fake_audio_old)
    ui_components.render_tts_audio(b"mp3data")
    assert calls == [(b"mp3data", "audio/mp3")]


def test_generate_quiz_question_includes_target_item():
    pool = [
        {"ru_accent": f"сло́во {i}", "vi": f"nghĩa {i}", "pronunciation": f"p{i}"}
        for i in range(5)
    ]
    for mode in ("ru_to_vi", "vi_to_ru", "audio_to_vi"):
        q = services._generate_quiz_question(pool, mode)
        assert q is not None
        assert "target_item" in q
        assert q["target_item"]["ru_accent"].startswith("сло́во ")


def test_apply_quiz_srs_result_updates_existing_notebook_items(monkeypatch, tmp_path):
    db_path = tmp_path / "quiz_srs.db"
    monkeypatch.setattr(services, "SQLITE_DB_PATH", db_path)
    monkeypatch.setattr(services, "SUPABASE_URL", "")
    monkeypatch.setattr(services, "SUPABASE_KEY", "")

    today = datetime.now().strftime("%Y-%m-%d")
    future = (datetime.now() + timedelta(days=10)).strftime("%Y-%m-%d")
    due_card = {"ru_accent": "кора́бль", "vi": "con tàu", "level": 1, "next_review": today, "lapses": 0}
    future_card = {"ru_accent": "мо́ре", "vi": "biển", "level": 3, "next_review": future, "lapses": 0}
    assert services.db_create_user("learner", {"vocab_notebook": [due_card, future_card]})
    monkeypatch.setattr(
        services.st, "session_state", {"auth_username": "learner", "saved_vocab_notebook": [due_card, future_card]}
    )

    # Từ đến hạn trả lời đúng → tăng level
    assert services.apply_quiz_srs_result(due_card, is_correct=True, operation_id="op-1") is True
    saved = services.db_get_user("learner")["vocab_notebook"]
    ship = next(x for x in saved if x["ru_accent"] == "кора́бль")
    assert ship["level"] == 2
    assert ship["next_review"] > today

    # Từ chưa đến hạn trả lời đúng → không tăng level ảo
    assert services.apply_quiz_srs_result(future_card, is_correct=True, operation_id="op-2") is False
    saved = services.db_get_user("learner")["vocab_notebook"]
    sea = next(x for x in saved if x["ru_accent"] == "мо́ре")
    assert sea["level"] == 3

    # Trả lời sai → đặt lại level 0, tăng lapses, lịch ôn hôm nay
    assert services.apply_quiz_srs_result(future_card, is_correct=False, operation_id="op-3") is True
    saved = services.db_get_user("learner")["vocab_notebook"]
    sea = next(x for x in saved if x["ru_accent"] == "мо́ре")
    assert sea["level"] == 0
    assert sea["lapses"] == 1
    assert sea["next_review"] == today

    # Từ ngoài sổ không tự tạo mới
    outside = {"ru_accent": "волна́", "vi": "con sóng"}
    assert services.apply_quiz_srs_result(outside, is_correct=False, operation_id="op-4") is False
    assert len(services.db_get_user("learner")["vocab_notebook"]) == 2


def test_extract_text_from_uploaded_doc_txt_and_limit():
    fake_file = SimpleNamespace(name="bai_giang.txt", getvalue=lambda: "Привет, мир!".encode("utf-8"))
    text, err = services.extract_text_from_uploaded_doc(fake_file)
    assert err is None
    assert text == "Привет, мир!"
    assert services.MAX_UPLOAD_EXTRACT_CHARS >= 4000
