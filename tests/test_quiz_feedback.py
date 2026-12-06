"""Hiệu ứng trắc nghiệm: trả lời đúng → qz-ok (có pháo giấy, đáp án sáng xanh); trả lời sai → qz-bad (rung, nút sai đỏ)."""
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = str(Path(__file__).resolve().parent.parent)
sys.path.insert(0, ROOT)

from vocab_ui import _quiz_feedback_html  # noqa: E402

OPTS = ["một", "hai", "ba", "bốn"]


def test_correct_answer_has_confetti_and_highlights_correct_option():
    html = _quiz_feedback_html(OPTS, "hai", "hai", "два = hai", seed=1)
    assert "qz-fb qz-ok" in html and "qz-fb qz-bad" not in html
    assert html.count("<i ") >= 10  # pháo giấy
    assert "st-key-quiz_opt_1 div.stButton" in html and "#35BE8E" in html  # đáp án đúng ở vị trí 1 được tô xanh
    assert "Chính xác" in html


def test_wrong_answer_shakes_and_marks_chosen_option_red():
    html = _quiz_feedback_html(OPTS, "hai", "ba", "два = hai", seed=1)
    assert "qz-fb qz-bad" in html and "qz-fb qz-ok" not in html and "<i " not in html
    assert "st-key-quiz_opt_1 div.stButton" in html  # vẫn cho thấy đáp án đúng
    assert "st-key-quiz_opt_2 div.stButton" in html and "rgba(229,72,77" in html  # nút chọn sai tô đỏ
    assert "Đáp án đúng: два = hai" in html


def test_feedback_is_html_safe():
    html = _quiz_feedback_html(OPTS, "hai", "ba", "<script>alert(1)</script>", seed=2)
    assert "<script>" not in html


def _quiz_app():
    at = AppTest.from_file(str(Path(ROOT) / "app.py"), default_timeout=60).run()
    next(r for r in at.radio if r.key == "vocab_mode_pills").set_value("Trắc nghiệm").run()
    return at


def _markdown_text(at):
    return "".join(str(m.value) for m in at.markdown)


def test_quiz_in_app_shows_effect_for_right_and_wrong_answers():
    seen = set()
    at = _quiz_app()
    assert not at.exception
    for _ in range(30):
        q = at.session_state["current_quiz"]
        want_right = "ok" not in seen
        target = q["correct"] if want_right else next(o for o in q["options"] if o != q["correct"])
        next(b for b in at.button if b.label == target).click().run()
        assert not at.exception
        text = _markdown_text(at)
        if 'class="qz-fb qz-ok"' in text:
            seen.add("ok")
        if 'class="qz-fb qz-bad"' in text:
            seen.add("bad")
        if seen == {"ok", "bad"}:
            break
        next(b for b in at.button if b.label == "Câu tiếp theo").click().run()
    assert seen == {"ok", "bad"}
