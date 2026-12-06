"""Kiểm thử giai đoạn 2: ngữ cảnh dịch, luyện gõ tiếng Nga, mini-quiz 6 cách, tìm & xóa lịch sử."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import data
import services


def test_russian_typing_normalization_and_evaluation():
    # Chấp nhận không gõ dấu trọng âm và dùng е thay ё
    ok, _ = services.evaluate_russian_typing("корабль", "кора́бль")
    assert ok
    ok, _ = services.evaluate_russian_typing("еще", "ещё")
    assert ok
    # Chấp nhận 1 trong 2 vế của cặp thể động từ НСВ — СВ
    ok, _ = services.evaluate_russian_typing("читать", "чита́ть — прочита́ть")
    assert ok
    ok, _ = services.evaluate_russian_typing("прочитать", "чита́ть — прочита́ть")
    assert ok
    # Sai chính tả trả về gợi ý rõ ràng
    ok, hint = services.evaluate_russian_typing("корабли", "кора́бль")
    assert not ok
    assert "6/7" in hint


def test_generate_typing_quiz_question():
    pool = [
        {"ru_accent": f"сло́во {i}", "vi": f"nghĩa {i}"}
        for i in range(5)
    ]
    q = services._generate_quiz_question(pool, "vi_to_ru_type")
    assert q is not None
    assert q["mode"] == "vi_to_ru_type"
    assert q["options"] == []
    assert q["target_item"]["ru_accent"] == q["correct"]


def test_domain_context_prompt_and_cache_isolation(monkeypatch):
    prompts = []

    def fake_rest(api_key, prompt_text, temperature=0.1, timeout_sec=22):
        prompts.append(prompt_text)
        return json.dumps({
            "main_translation": "thân tàu" if "Đóng tàu" in prompt_text else "tòa nhà",
            "ru_version": "ко́рпус",
            "vi_version": "thân tàu" if "Đóng tàu" in prompt_text else "tòa nhà",
            "en_version": "hull" if "Đóng tàu" in prompt_text else "building",
        }), None, "gemini-2.5-flash"

    monkeypatch.setattr(services, "call_gemini_fast_rest", fake_rest)
    monkeypatch.setattr(services.st, "session_state", {})

    r1, err1, _, _ = services.call_gemini_smart_translate(
        "AIzaFakeKey123456789012345", "корпус", data.DIRECTION_OPTIONS[1], domain_context="general"
    )
    r2, err2, _, _ = services.call_gemini_smart_translate(
        "AIzaFakeKey123456789012345", "корпус", data.DIRECTION_OPTIONS[1], domain_context="maritime"
    )
    assert err1 is None and err2 is None
    assert r1["main_translation"] == "tòa nhà"
    assert r2["main_translation"] == "thân tàu"
    assert len(prompts) == 2
    assert "Đóng tàu" in prompts[1]


def test_cases_drill_bank_integrity():
    bank = data.RUSSIAN_CASES_DRILL_BANK
    assert len(bank) >= 20
    for item in bank:
        assert item["case"] and item["prompt"] and item["explanation"]
        assert len(item["options"]) == 4
        assert len(set(item["options"])) == 4
        assert item["correct"] in item["options"]


def test_filter_and_delete_translation_history(monkeypatch, tmp_path):
    db_path = tmp_path / "hist.db"
    monkeypatch.setattr(services, "SQLITE_DB_PATH", db_path)
    monkeypatch.setattr(services, "SUPABASE_URL", "")
    monkeypatch.setattr(services, "SUPABASE_KEY", "")

    h1 = {"time": "10:00 06/12", "preview": "кора́бль", "full_source": "кора́бль", "result": {"main_translation": "con tàu"}}
    h2 = {"time": "10:05 06/12", "preview": "общежи́тие", "full_source": "общежи́тие", "result": {"main_translation": "ký túc xá"}}
    assert services.db_create_user("learner", {"translation_history": [h2, h1]})
    monkeypatch.setattr(
        services.st, "session_state", {"auth_username": "learner", "translation_history": [h2, h1]}
    )

    # Tìm theo tiếng Nga không cần dấu trọng âm và theo nghĩa tiếng Việt
    assert len(services.filter_translation_history([h2, h1], "корабль")) == 1
    assert len(services.filter_translation_history([h2, h1], "ký túc xá")) == 1
    assert len(services.filter_translation_history([h2, h1], "")) == 2

    # Xóa 1 mục và kiểm tra lưu xuống DB
    assert services.delete_translation_history_entry("10:00 06/12", "кора́бль") is True
    remaining = services.db_get_user("learner")["translation_history"]
    assert len(remaining) == 1
    assert remaining[0]["full_source"] == "общежи́тие"
