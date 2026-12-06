import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import services
from data import DIRECTION_OPTIONS


SOURCE = " ".join(["Привет"] * 450)


@pytest.mark.parametrize("fail_all", [True, False])
def test_incomplete_translation_is_not_returned_or_cached(monkeypatch, fail_all):
    monkeypatch.setattr(services.st, "session_state", {})
    segments = services.chunk_text_smart(SOURCE)
    failed_segment = segments[-1]
    calls = []

    def incomplete(text, source, target):
        calls.append(text)
        return None if fail_all or text == failed_segment else "Xin chào"

    monkeypatch.setattr(services, "_try_multi_endpoint_translate", incomplete)
    result = services._free_translations({"vi": (SOURCE, "ru")})["vi"]
    assert len(calls) == len(segments)
    assert result.text == ""
    assert result.failed_chunks == (len(calls) if fail_all else segments.count(failed_segment))
    assert result.total_chunks == len(segments)

    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda *_: "Đã dịch")
    result = services._free_translations({"vi": (SOURCE, "ru")})["vi"]
    assert result.text == "\n".join(["Đã dịch"] * len(segments))
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda *_: pytest.fail("complete translation was not cached"))
    assert services.fast_free_translate(SOURCE, "ru", "vi") == result.text


def test_identical_name_is_valid_and_optional_language_is_reported(monkeypatch):
    monkeypatch.setattr(services.st, "session_state", {})
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda text, _, target: text if target == "vi" else None)
    result = services.fallback_fast_translate("Anna", DIRECTION_OPTIONS[1])
    assert result["translation_complete"]
    assert result["main_translation"] == "Anna"
    assert result["translation_failures"] == {"en": (1, 1)}

    result = services.fallback_fast_translate("Anna", DIRECTION_OPTIONS[3])
    assert not result["translation_complete"]
    assert result["main_translation"] == ""
    assert "en" in result["translation_failures"]


def test_translation_ui_retries_and_only_saves_complete_primary_result(monkeypatch):
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=15).run()
    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda *_: None)
    at.text_area(key="input_text_area").set_value(SOURCE).run()
    next(button for button in at.button if button.label == "Dịch & Phân tích").click().run()
    assert not at.exception
    assert not at.session_state["translation_history"]
    assert not at.session_state["last_translation_result"]["translation_complete"]
    assert any("Tiếng Việt chưa dịch xong" in warning.value for warning in at.warning)
    assert all(button.label != "Nghe bản dịch" for button in at.button)

    monkeypatch.setattr(services, "_try_multi_endpoint_translate", lambda _, src, target: "Xin chào" if target == "vi" else None)
    at.button(key="retry_translation").click().run()
    assert not at.exception
    assert len(at.session_state["translation_history"]) == 1
    assert at.session_state["last_translation_result"]["translation_complete"]
    assert any("Tiếng Anh chưa dịch xong" in warning.value for warning in at.warning)
    assert any(button.label == "Nghe bản dịch" for button in at.button)
