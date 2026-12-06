"""Âm thanh hiệu ứng trắc nghiệm: tạo đúng định dạng WAV, và chỉ phát khi bật công tắc, mỗi câu một lần."""
import io
import sys
import wave
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = str(Path(__file__).resolve().parent.parent)
sys.path.insert(0, ROOT)

import pytest  # noqa: E402

from sound_fx import sfx_wav  # noqa: E402


@pytest.mark.parametrize("kind", ["correct", "wrong"])
def test_wav_is_valid_short_and_not_clipped(kind):
    data = sfx_wav(kind)
    with wave.open(io.BytesIO(data)) as w:
        assert (w.getnchannels(), w.getsampwidth()) == (1, 2)
        duration = w.getnframes() / w.getframerate()
        assert 0.3 <= duration <= 1.0
        samples = w.readframes(w.getnframes())
    peak = max(abs(int.from_bytes(samples[i:i + 2], "little", signed=True)) for i in range(0, len(samples), 2))
    assert 0.2 * 32767 < peak < 0.9 * 32767  # đủ to nhưng không chói/vỡ tiếng


def test_correct_and_wrong_sounds_differ_and_bad_kind_rejected():
    assert sfx_wav("correct") != sfx_wav("wrong")
    with pytest.raises(ValueError):
        sfx_wav("khac")


def _quiz_app():
    at = AppTest.from_file(str(Path(ROOT) / "app.py"), default_timeout=60).run()
    next(r for r in at.radio if r.key == "vocab_mode_pills").set_value("Trắc nghiệm").run()
    return at


def _answer(at, right: bool):
    q = at.session_state["current_quiz"]
    target = q["correct"] if right else next(o for o in q["options"] if o != q["correct"])
    next(b for b in at.button if b.label == target).click().run()


def test_sound_plays_once_after_answer_and_not_before():
    at = _quiz_app()
    assert not at.exception and len(at.get("audio")) == 0
    _answer(at, right=True)
    assert not at.exception and len(at.get("audio")) == 1
    at.run()  # chạy lại trang (vd. đổi tùy chọn) → không phát lại cùng câu
    assert len(at.get("audio")) == 0


def test_sound_can_be_turned_off():
    at = _quiz_app()
    next(t for t in at.toggle if t.key == "quiz_sound").set_value(False).run()
    _answer(at, right=False)
    assert not at.exception and len(at.get("audio")) == 0
