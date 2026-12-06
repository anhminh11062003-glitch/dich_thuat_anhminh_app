"""Từ lưu trong sổ từ trước (thiếu cấp độ / bản dịch ví dụ) phải được bổ sung khi hiển thị thẻ."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from data import ALL_VOCAB_DECKS  # noqa: E402
from vocab_ui import enrich_from_library  # noqa: E402


def _library_item(headword: str):
    return next(it for deck in ALL_VOCAB_DECKS.values() for it in deck if it["ru_accent"] == headword)


def _old_style_note(ref):
    """Dạng thẻ sổ cá nhân lưu từ phiên bản cũ: chỉ có các trường cũ."""
    return {k: ref[k] for k in ("ru_accent", "en", "vi", "pronunciation", "example")} | {"level": 1, "next_review": "2026-01-01", "mastered": False}


def test_old_notebook_item_gets_example_translation_and_level():
    ref = _library_item("Остано́вка")
    note = _old_style_note(ref)
    out = enrich_from_library(note)
    assert out["example_vi"] == ref["example_vi"]
    assert out["cefr"] == ref["cefr"]
    assert out["level"] == 1 and out["next_review"] == "2026-01-01"  # tiến độ học giữ nguyên
    assert "example_vi" not in note  # không sửa dữ liệu gốc


def test_enrich_matches_even_when_stress_mark_missing():
    ref = _library_item("Остано́вка")
    note = _old_style_note(ref) | {"ru_accent": "Остановка"}
    assert enrich_from_library(note)["example_vi"] == ref["example_vi"]


def test_enrich_does_not_override_or_mismatch_user_data():
    ref = _library_item("Остано́вка")
    custom = _old_style_note(ref) | {"example": "Моя собственная фраза.", "vi": "nghĩa riêng"}
    out = enrich_from_library(custom)
    assert out["vi"] == "nghĩa riêng"
    assert "example_vi" not in out or not out["example_vi"]  # ví dụ do người dùng sửa → không gán bản dịch của ví dụ khác
    assert enrich_from_library({"ru_accent": "Слово, không có trong kho", "vi": "x"}) == {"ru_accent": "Слово, không có trong kho", "vi": "x"}
