"""Âm thanh hiệu ứng ngắn (đúng / sai) tạo bằng code — không cần tệp âm thanh, chỉ dùng thư viện chuẩn của Python."""
import io
import math
import struct
import wave
from functools import lru_cache
from typing import List, Tuple

SAMPLE_RATE = 22050
_PEAK = 0.55  # chừa dư địa để âm không chói/vỡ tiếng

# (tần số Hz, thời điểm bắt đầu giây, độ dài giây, độ vang/tắt dần)
_CORRECT_NOTES: Tuple[Tuple[float, float, float, float], ...] = (
    (659.25, 0.00, 0.22, 7.0),   # Mi5
    (783.99, 0.09, 0.22, 7.0),   # Sol5
    (1046.50, 0.18, 0.42, 5.0),  # Đô6 (nốt cuối ngân dài hơn)
)
_WRONG_NOTES: Tuple[Tuple[float, float, float, float], ...] = (
    (196.00, 0.00, 0.16, 9.0),   # Sol3
    (146.83, 0.13, 0.34, 6.0),   # Rê3 (trầm hơn → cảm giác «hụt»)
)


def _add_note(buf: List[float], freq: float, start: float, dur: float, decay: float, harmonic: float) -> None:
    first = int(start * SAMPLE_RATE)
    count = int(dur * SAMPLE_RATE)
    attack = 0.006
    for n in range(count):
        t = n / SAMPLE_RATE
        env = min(1.0, t / attack) * math.exp(-decay * t / dur * 1.0)
        wave_val = math.sin(2 * math.pi * freq * t) + harmonic * math.sin(2 * math.pi * freq * 2 * t)
        idx = first + n
        if idx < len(buf):
            buf[idx] += wave_val * env


@lru_cache(maxsize=4)
def sfx_wav(kind: str) -> bytes:
    """Trả về dữ liệu WAV (mono, 16-bit) cho «correct» (tiếng ting đi lên) hoặc «wrong» (tiếng trầm đi xuống)."""
    if kind not in ("correct", "wrong"):
        raise ValueError(f"Loại âm thanh không hợp lệ: {kind}")
    notes = _CORRECT_NOTES if kind == "correct" else _WRONG_NOTES
    harmonic = 0.22 if kind == "correct" else 0.45
    total = max(start + dur for _, start, dur, _ in notes) + 0.05
    buf = [0.0] * int(total * SAMPLE_RATE)
    for freq, start, dur, decay in notes:
        _add_note(buf, freq, start, dur, decay, harmonic)
    peak = max(abs(v) for v in buf) or 1.0
    scale = _PEAK / peak
    fade = int(0.01 * SAMPLE_RATE)  # tắt dần ở cuối để không bị «tách»
    for i in range(1, min(fade, len(buf)) + 1):
        buf[-i] *= i / fade
    frames = b"".join(struct.pack("<h", int(max(-1.0, min(1.0, v * scale)) * 32767)) for v in buf)
    out = io.BytesIO()
    with wave.open(out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(frames)
    return out.getvalue()
