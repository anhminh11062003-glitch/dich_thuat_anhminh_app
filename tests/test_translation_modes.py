"""Kiểm thử hai phần dịch: «Dịch nhanh» (chỉ bản dịch) và «Dịch & Học» (ngữ pháp + từ vựng cá nhân hóa)."""
import json
import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import services
import translate_ui
from data import DIRECTION_OPTIONS, MAX_HISTORY_ITEMS, MAX_QUICK_HISTORY_ITEMS

KEY = "AIzaFakeKey123456789012345"
RU_TO_VI, VI_TO_RU, THREE_WAY = DIRECTION_OPTIONS[1], DIRECTION_OPTIONS[2], DIRECTION_OPTIONS[3]
ANALYSIS_FIELDS = ("sentence_grammar", "vocabulary_table", "cases_table", "verb_conjugation", "synonyms")


@pytest.fixture
def local_db(monkeypatch, tmp_path):
    monkeypatch.setattr(services, "SQLITE_DB_PATH", tmp_path / "accounts.db")
    monkeypatch.setattr(services, "SUPABASE_URL", "")
    monkeypatch.setattr(services, "SUPABASE_KEY", "")


def stub_gemini(monkeypatch, reply, *, plain_session=True):
    """Thay call_gemini_fast_rest; trả về danh sách các (prompt, timeout) đã gửi.

    `plain_session=True` còn thay st.session_state bằng dict thường (cho test hàm thuần);
    test chạy AppTest phải đặt False để không làm hỏng session của AppTest."""
    sent = []

    def fake_rest(api_key, prompt_text, temperature=0.1, timeout_sec=22):
        sent.append((prompt_text, timeout_sec))
        payload = reply(prompt_text) if callable(reply) else reply
        return (json.dumps(payload), None, "gemini-test") if payload is not None else (None, "Lỗi mạng: hết giờ", "")

    monkeypatch.setattr(services, "call_gemini_fast_rest", fake_rest)
    if plain_session:
        monkeypatch.setattr(services.st, "session_state", {})
    return sent


# --------------------------------------------------------------------------- Dịch nhanh

def test_quick_prompt_is_minimal_and_result_has_only_translation(monkeypatch):
    sent = stub_gemini(monkeypatch, {"main_translation": "Xin chào"})
    result, err, _, model = services.call_gemini_quick_translate(KEY, "Привет", RU_TO_VI)
    assert err is None and model == "gemini-test"
    assert result["main_translation"] == "Xin chào" and result["mode"] == "quick"
    assert not result["vocabulary_table"] and not result["sentence_grammar"] and not result["morphology"]
    prompt, timeout = sent[0]
    assert all(field not in prompt for field in ANALYSIS_FIELDS)
    assert timeout == services.QUICK_TIMEOUT_SHORT_SEC


def test_quick_uses_longer_timeout_for_long_text_and_caches_results(monkeypatch):
    sent = stub_gemini(monkeypatch, {"main_translation": "Tôi đang học"})
    long_text = "Я учу русский язык. " * 120
    services.call_gemini_quick_translate(KEY, long_text, RU_TO_VI)
    assert sent[0][1] == services.QUICK_TIMEOUT_LONG_SEC
    cached, err, _, model = services.call_gemini_quick_translate(KEY, long_text, RU_TO_VI)
    assert (err, model) == (None, "Cache") and len(sent) == 1
    assert cached["main_translation"] == "Tôi đang học"


def test_quick_and_study_caches_do_not_mix(monkeypatch):
    sent = stub_gemini(monkeypatch, {"main_translation": "Xin chào", "vi_version": "Xin chào", "en_version": "Hello"})
    services.call_gemini_quick_translate(KEY, "Привет", RU_TO_VI)
    services.call_gemini_smart_translate(KEY, "Привет", RU_TO_VI)
    assert len(sent) == 2
    assert "sentence_grammar" in sent[1][0] and "sentence_grammar" not in sent[0][0]


def test_quick_still_forces_russian_for_vietnamese_input(monkeypatch):
    stub_gemini(monkeypatch, {"main_translation": "Xin chào"})  # model trả nhầm tiếng Việt
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda text, src, tgt: "Привет")
    result, err, _, _ = services.call_gemini_quick_translate(KEY, "Xin chào", VI_TO_RU)
    assert err is None and result["main_translation"] == "Привет"


def test_quick_three_way_composes_all_versions_and_rejects_partial(monkeypatch):
    stub_gemini(monkeypatch, {"ru_version": "Привет", "vi_version": "Xin chào", "en_version": "Hello"})
    result, err, _, _ = services.call_gemini_quick_translate(KEY, "Привет", THREE_WAY)
    assert err is None
    assert result["main_translation"] == "Tiếng Việt:\nXin chào\n\nTiếng Nga:\nПривет\n\nTiếng Anh:\nHello"

    stub_gemini(monkeypatch, {"ru_version": "Привет", "vi_version": "Xin chào"})
    result, err, _, _ = services.call_gemini_quick_translate(KEY, "Привет", THREE_WAY)
    assert result is None and "ba ngôn ngữ" in err


def test_quick_reports_gemini_failure_so_ui_can_fall_back(monkeypatch):
    stub_gemini(monkeypatch, None)
    result, err, _, model = services.call_gemini_quick_translate(KEY, "Привет", RU_TO_VI)
    assert result is None and "Lỗi mạng" in err and model == ""


def test_free_fallback_in_fast_mode_skips_the_extra_english_request(monkeypatch):
    monkeypatch.setattr(services.st, "session_state", {})
    targets = []

    def fake(text, src, tgt):
        targets.append(tgt)
        return "Xin chào"

    monkeypatch.setattr(services, "_try_multi_endpoint_translate", fake)
    result = services.fallback_fast_translate("Привет", RU_TO_VI, fast=True)
    assert targets == ["vi"] and result["translation_complete"] and result["main_translation"] == "Xin chào"
    assert not result["translation_failures"]

    targets.clear()
    monkeypatch.setattr(services.st, "session_state", {})
    services.fallback_fast_translate("Привет", RU_TO_VI)
    assert sorted(targets) == ["en", "vi"]


# --------------------------------------------------------------------------- Dịch & Học

def test_study_prompt_includes_learner_profile_only_when_given(monkeypatch):
    sent = stub_gemini(monkeypatch, {"main_translation": "Xin chào"})
    profile = {"level": "B1", "domain": "maritime", "goal": "đọc giáo trình thủy động lực"}
    services.call_gemini_smart_translate(KEY, "Это хороший корабль.", RU_TO_VI, learner_profile=profile)
    services.call_gemini_smart_translate(KEY, "Это хороший корабль!", RU_TO_VI)
    with_profile, legacy = sent[0][0], sent[1][0]
    assert "HỒ SƠ NGƯỜI HỌC" in with_profile and "B1" in with_profile and "đọc giáo trình thủy động lực" in with_profile
    assert '"importance"' in with_profile and '"reason"' in with_profile
    assert "HỒ SƠ NGƯỜI HỌC" not in legacy and '"importance"' not in legacy


def test_study_cache_is_keyed_by_profile(monkeypatch):
    sent = stub_gemini(monkeypatch, {"main_translation": "Xin chào", "en_version": "Hello"})
    a1, b2 = {"level": "A1"}, {"level": "B2"}
    services.call_gemini_smart_translate(KEY, "корпус", RU_TO_VI, learner_profile=a1)
    services.call_gemini_smart_translate(KEY, "корпус", RU_TO_VI, learner_profile=a1)
    services.call_gemini_smart_translate(KEY, "корпус", RU_TO_VI, learner_profile=b2)
    assert len(sent) == 2
    assert "A0–A1" in sent[0][0] and "CHUYÊN SÂU" in sent[1][0]


def test_study_cache_hit_returns_a_copy_that_is_safe_to_personalize(monkeypatch):
    stub_gemini(monkeypatch, {"main_translation": "tàu", "en_version": "ship", "vocabulary_table": [{"ru_accent": "кора́бль", "vi": "tàu"}]})
    first, *_ = services.call_gemini_smart_translate(KEY, "корабль", RU_TO_VI, learner_profile={"level": "A2"})
    first["vocabulary_table"].clear()
    again, _, _, model = services.call_gemini_smart_translate(KEY, "корабль", RU_TO_VI, learner_profile={"level": "A2"})
    assert model == "Cache" and again["vocabulary_table"][0]["ru_accent"] == "кора́бль"


def test_validate_cleans_new_grammar_and_vocabulary_fields_and_keeps_legacy_shape():
    parsed = {
        "main_translation": "Con tàu rất lớn.",
        "sentence_grammar": [
            {"segment": "большой", "grammar_tag": "Tính từ", "explanation": "Hợp giống", "importance": "3", "tip": "x" * 400},
            {"segment": "корабль", "grammar_tag": "Danh từ", "explanation": "Cách 1", "importance": 9},
        ],
        "vocabulary_table": [
            {"ru_accent": "кора́бль", "vi": "tàu", "en": "ship", "pos": "n.", "cefr": "b1", "importance": 2,
             "reason": "Thuật ngữ đóng tàu", "example": "Это большой кора́бль.", "example_vi": "Đây là con tàu lớn."},
            {"ru_accent": "па́луба", "vi": "boong tàu", "en": "deck", "cefr": "zz", "importance": "x"},
            {"ru_accent": "винт", "vi": "chân vịt", "en": "propeller"},
        ],
    }
    out = services.validate_and_clean_ai_result(parsed, "sentence", RU_TO_VI, "Корабль большой.")
    grammar, vocab = out["sentence_grammar"], out["vocabulary_table"]
    assert grammar[0]["importance"] == 3 and len(grammar[0]["tip"]) == 160
    assert "importance" not in grammar[1]  # 9 nằm ngoài 1–3
    assert vocab[0] == {
        "ru_accent": "кора́бль", "vi": "tàu", "en": "ship", "pos": "n.", "cefr": "B1", "importance": 2,
        "reason": "Thuật ngữ đóng tàu", "example": "Это большой кора́бль.", "example_vi": "Đây là con tàu lớn.",
    }
    assert set(vocab[1]) == {"ru_accent", "vi", "en"}  # cefr/importance sai bị bỏ
    assert vocab[2] == {"ru_accent": "винт", "vi": "chân vịt", "en": "propeller"}  # dạng cũ giữ nguyên


# --------------------------------------------------------------------------- Cá nhân hóa từ vựng

def test_personalize_hides_known_words_ignoring_stress_marks_and_yo():
    notebook = [
        {"ru_accent": "кора́бль", "vi": "tàu"},
        {"ru_accent": "ещё", "vi": "nữa", "mastered": True},
        {"ru_accent": "чита́ть — прочита́ть", "vi": "đọc"},
    ]
    vocab = [
        {"ru_accent": "корабль", "vi": "tàu", "importance": 3},
        {"ru_accent": "еще", "vi": "nữa", "importance": 3},
        {"ru_accent": "читать", "vi": "đọc", "importance": 2},
        {"ru_accent": "па́луба", "vi": "boong tàu", "importance": 2},
    ]
    fresh, hidden = services.personalize_vocabulary(vocab, notebook, {"level": "A2"})
    assert [w["ru_accent"] for w in fresh] == ["па́луба"] and hidden == 3


def test_personalize_orders_by_importance_then_level_and_does_not_mutate_inputs():
    vocab = [
        {"ru_accent": "а", "vi": "1", "importance": 1, "cefr": "B1"},
        {"ru_accent": "б", "vi": "2", "importance": 3, "cefr": "C1"},
        {"ru_accent": "в", "vi": "3", "importance": 3, "cefr": "B1"},  # sát «một bậc trên A2» hơn C1
        {"ru_accent": "г", "vi": "4"},  # không có importance → cuối
        {"ru_accent": "в", "vi": "trùng"},  # trùng từ → bỏ
    ]
    snapshot = json.loads(json.dumps(vocab))
    fresh, hidden = services.personalize_vocabulary(vocab, [], {"level": "A2"}, limit=3)
    assert [w["ru_accent"] for w in fresh] == ["в", "б", "а"] and hidden == 0
    assert vocab == snapshot
    fresh[0]["vi"] = "đã sửa"
    assert vocab[2]["vi"] == "3"


def test_personalize_handles_empty_and_malformed_input():
    assert services.personalize_vocabulary(None, None) == ([], 0)
    assert services.personalize_vocabulary([{"vi": "không có từ Nga"}, "x", None], [{"ru_accent": ""}, "x"]) == ([], 0)


# --------------------------------------------------------------------------- Hồ sơ học & lịch sử

def test_learner_profile_is_normalized_with_safe_defaults():
    assert services.normalize_learner_profile(None) == services.DEFAULT_LEARNER_PROFILE
    assert services.normalize_learner_profile({"level": "z9", "domain": "x", "goal": 5}) == {
        "level": "A1", "domain": "general", "goal": "5",
    }
    clean = services.normalize_learner_profile({"level": " b2 ", "domain": "maritime", "goal": "  học \n  tốt " + "y" * 200})
    assert clean["level"] == "B2" and clean["domain"] == "maritime"
    assert clean["goal"].startswith("học tốt y") and len(clean["goal"]) == services.MAX_LEARNER_GOAL_CHARS
    assert services.learner_level_from_profile({"level": "A0"}) == "beginner"
    assert services.learner_level_from_profile({"level": "A2"}) == "advanced"


def test_learner_profile_persists_in_account_and_restores_on_login(local_db, monkeypatch):
    assert services.db_create_user("learner", {"password_hash": "x", "token_version": 1})
    monkeypatch.setattr(services.st, "session_state", {"auth_username": "learner"})
    assert services.save_learner_profile({"level": "B1", "domain": "academic", "goal": "TРКИ"})
    stored = services.db_get_user("learner")["learner_profile"]
    assert stored == {"level": "B1", "domain": "academic", "goal": "TРКИ"}

    fresh_browser = {}
    monkeypatch.setattr(services.st, "session_state", fresh_browser)
    services.apply_user_payload_to_session("learner", services.db_get_user("learner"))
    assert fresh_browser["learner_profile"] == stored
    assert fresh_browser["learner_level"] == "advanced" and fresh_browser["translation_domain"] == "academic"
    assert fresh_browser["domain_select"] == "academic"

    legacy_browser = {"learner_profile": {"level": "C1", "domain": "general", "goal": ""}}
    monkeypatch.setattr(services.st, "session_state", legacy_browser)
    services.apply_user_payload_to_session("old", {"password_hash": "x"})  # tài khoản cũ chưa có hồ sơ
    assert legacy_browser["learner_profile"]["level"] == "C1"


def test_guest_profile_is_kept_in_session_only(monkeypatch):
    state = {}
    monkeypatch.setattr(services.st, "session_state", state)
    assert services.save_learner_profile({"level": "A2"})
    assert state["learner_profile"]["level"] == "A2" and state["learner_level"] == "advanced"


def test_history_limits_are_per_mode_so_quick_translations_do_not_evict_study_history():
    study = [{"full_source": f"s{i}"} for i in range(MAX_HISTORY_ITEMS)]  # mục cũ không có khóa mode = study
    quick = [{"full_source": f"q{i}", "mode": "quick"} for i in range(MAX_QUICK_HISTORY_ITEMS + 5)]
    trimmed = services._trim_history([*quick, *study])
    assert len(services.history_for_mode(trimmed, "quick")) == MAX_QUICK_HISTORY_ITEMS
    assert len(services.history_for_mode(trimmed, "study")) == MAX_HISTORY_ITEMS
    assert services.history_mode({"mode": "study"}) == services.history_mode({}) == "study"


def test_delete_history_entry_only_touches_the_requested_mode(local_db, monkeypatch):
    same = {"time": "10:00 06/12", "full_source": "корабль", "preview": "корабль"}
    quick, study = {**same, "mode": "quick"}, {**same, "mode": "study"}
    assert services.db_create_user("learner", {"translation_history": [quick, study]})
    monkeypatch.setattr(services.st, "session_state", {"auth_username": "learner"})
    assert services.delete_translation_history_entry("10:00 06/12", "корабль", mode="study") is True
    assert services.db_get_user("learner")["translation_history"] == [quick]
    assert services.delete_translation_history_entry("10:00 06/12", "корабль", mode="study") is False


# --------------------------------------------------------------------------- Giao diện

def test_app_has_two_translation_tabs_with_independent_widgets(monkeypatch):
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda text, src, tgt: "Xin chào" if tgt == "vi" else None)
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20).run()
    assert not at.exception
    assert len(at.tabs) >= 4
    assert [t.label for t in at.tabs[:2]] == [":material/bolt: Dịch nhanh", ":material/translate: Dịch & Học"]

    at.text_area(key="quick_input_text").set_value("Привет").run()
    at.button(key="quick_translate_btn").click().run()
    assert not at.exception
    quick = at.session_state["quick_last_result"]
    assert quick["main_translation"] == "Xin chào" and quick["mode"] == "quick"
    assert not quick["vocabulary_table"]
    # tab Dịch & Học không bị ảnh hưởng: chưa có kết quả, chưa có mục lịch sử của nó
    assert not at.session_state["last_translation_result"] if "last_translation_result" in at.session_state else True
    history = at.session_state["translation_history"]
    assert [h["mode"] for h in history] == ["quick"]
    assert set(history[0]["result"]) <= set(translate_ui._QUICK_HISTORY_FIELDS)
    assert any(b.label == "Phân tích sâu →" for b in at.button)
    assert [b.key for b in at.button if b.label == "Dịch nhanh"] == ["quick_translate_btn"]


def test_quick_translation_does_not_consume_shared_demo_quota(monkeypatch):
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda text, src, tgt: "Xin chào" if tgt == "vi" else None)
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20).run()
    at.text_area(key="quick_input_text").set_value("Привет").run()
    at.button(key="quick_translate_btn").click().run()
    assert not at.exception
    assert at.session_state["quick_meta_badge"].startswith("Bộ dịch miễn phí")
    assert at.session_state["demo_usage"]["count"] == 0


def test_study_tab_shows_profile_editor_and_labels_free_result_as_basic(monkeypatch):
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda text, src, tgt: "Xin chào" if tgt == "vi" else "Hello")
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20).run()
    assert any("Hồ sơ học của bạn" in e.label for e in at.expander)
    at.text_area(key="input_text_area").set_value("Привет").run()
    next(b for b in at.button if b.label == "Dịch & Phân tích").click().run()
    assert not at.exception
    assert at.session_state["last_meta_badge"].startswith("Dịch cơ bản")
    assert [h["mode"] for h in at.session_state["translation_history"]] == ["study"]
    assert any("Đang xem bản dịch cơ bản." in i.value for i in at.info)


# --------------------------------------------------------------------------- Lỗi có sẵn đã sửa

def test_incomplete_ai_result_is_not_cached_so_retry_calls_gemini_again(monkeypatch):
    replies = iter([
        {"main_translation": "Xin chào"},  # thiếu en_version → chưa đầy đủ
        {"main_translation": "Xin chào", "en_version": "Hello"},
    ])
    sent = stub_gemini(monkeypatch, lambda _prompt: next(replies))

    first, *_ = services.call_gemini_smart_translate(KEY, "Привет", RU_TO_VI)
    assert first["translation_failures"] == {"en": (0, 0)}

    retry, err, _, model = services.call_gemini_smart_translate(KEY, "Привет", RU_TO_VI)
    assert err is None and model == "gemini-test" and len(sent) == 2  # gọi lại Gemini, không trả bản thiếu từ cache
    assert not retry.get("translation_failures") and retry["en_version"] == "Hello"

    again, _, _, model = services.call_gemini_smart_translate(KEY, "Привет", RU_TO_VI)
    assert model == "Cache" and len(sent) == 2  # bản đầy đủ thì được cache như cũ


def test_retry_button_recovers_when_gemini_first_omits_english(monkeypatch):
    replies = iter([
        {"main_translation": "Xin chào"},
        {"main_translation": "Xin chào", "en_version": "Hello"},
    ])
    stub_gemini(monkeypatch, lambda _prompt: next(replies), plain_session=False)
    monkeypatch.setattr(services, "discover_working_gemini_models", lambda key: (["gemini-test"], None))
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
    at.session_state["saved_gemini_api_key"] = KEY
    at.run()
    at.text_area(key="input_text_area").set_value("Привет").run()
    next(b for b in at.button if b.label == "Dịch & Phân tích").click().run()
    assert not at.exception
    assert any("Tiếng Anh chưa dịch xong" in w.value for w in at.warning)

    at.button(key="retry_translation").click().run()
    assert not at.exception
    assert not any("chưa dịch xong" in w.value for w in at.warning)
    assert at.session_state["last_translation_result"]["en_version"] == "Hello"


def test_demo_quota_is_charged_only_for_real_gemini_calls_not_cache_hits(local_db, monkeypatch):
    stub_gemini(monkeypatch, {"main_translation": "Xin chào", "en_version": "Hello"}, plain_session=False)
    monkeypatch.setattr(services, "SHARED_DEMO_GEMINI_KEY", KEY)
    monkeypatch.setattr(services, "DAILY_DEMO_LIMIT", 12)
    assert services.db_create_user("learner", {"password_hash": "x", "token_version": 1})

    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
    at.session_state["auth_username"] = "learner"
    at.run()
    translate = lambda: next(b for b in at.button if b.label == "Dịch & Phân tích").click().run()
    used = lambda: services.db_get_user("learner")["demo_usage"]["count"]

    at.text_area(key="input_text_area").set_value("Привет").run()
    translate()
    assert not at.exception and used() == 1

    translate()  # cùng văn bản, cùng cài đặt → trúng cache
    assert not at.exception and used() == 1
    assert at.session_state["last_meta_badge"].startswith("Cache (Dùng thử 11/12)")

    at.text_area(key="input_text_area").set_value("Спасибо").run()
    translate()  # văn bản mới → gọi Gemini thật
    assert not at.exception and used() == 2
