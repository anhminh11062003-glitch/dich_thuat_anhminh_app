"""Hướng dẫn trong tab Từ vựng: người mới thấy khung 3 bước, người đã có sổ vẫn mở lại được qua ô hướng dẫn."""
import sys
from datetime import date
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = str(Path(__file__).resolve().parent.parent)
sys.path.insert(0, ROOT)

GUIDE_LABEL = "Hướng dẫn cách dùng tab Từ vựng"


def _run(notebook=None):
    at = AppTest.from_file(str(Path(ROOT) / "app.py"), default_timeout=60)
    if notebook is not None:
        at.session_state["saved_vocab_notebook"] = notebook
    return at.run()


def _expander_labels(at):
    return [e.label for e in at.expander]


def test_new_user_sees_welcome_card_and_start_button():
    at = _run()
    assert not at.exception
    assert any(b.label.startswith("Bắt đầu học") for b in at.button)
    assert GUIDE_LABEL not in _expander_labels(at)


def test_user_with_notebook_can_still_open_guide():
    note = {"ru_accent": "Спаси́бо", "vi": "Cảm ơn", "en": "Thanks", "pronunciation": "xpa-xí-ba",
            "example": "Спаси́бо большо́е за по́мощь!", "level": 0, "next_review": date.today().isoformat(), "mastered": False}
    at = _run([note])
    assert not at.exception
    assert GUIDE_LABEL in _expander_labels(at)
    assert not any(b.label.startswith("Bắt đầu học") for b in at.button)


def test_guide_stays_available_after_hiding_welcome_card():
    at = _run()
    next(b for b in at.button if b.label == "Ẩn hướng dẫn").click().run()
    assert not at.exception
    assert GUIDE_LABEL in _expander_labels(at)


def test_bulk_import_and_clear_do_not_raise_widget_error():
    at = _run()
    at.session_state["vocab_mode_pills"] = "Thư viện & sổ"
    at.run()
    at.text_area(key="bulk_text").set_value("остойчивость — tính ổn định — stability\nметацентр | tâm nghiêng").run()
    next(b for b in at.button if b.key == "bulk_import").click().run()
    assert not at.exception
    assert at.text_area(key="bulk_text").value == ""
