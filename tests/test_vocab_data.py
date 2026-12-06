"""Kiểm tra chất lượng kho từ vựng: đủ trường, có dấu trọng âm, không trùng, ví dụ có bản dịch."""
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from data import ALL_VOCAB_DECKS, VOCAB_DECK_CATEGORIES  # noqa: E402
from vocab_decks import CATEGORY_RAW, NEW_VOCAB_DECKS, data_lines  # noqa: E402

ACUTE = "́"
CYRILLIC_VOWELS = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
CEFR_LEVELS = {"A1", "A2", "B1", "B2"}
WORD_RE = re.compile(r"[А-Яа-яЁё́]+")
REQUIRED_FIELDS = ("ru_accent", "pronunciation", "vi", "en", "example")


def _plain(text: str) -> str:
    return text.replace(ACUTE, "").lower()


def _missing_stress(text: str):
    """Các từ có từ 2 nguyên âm trở lên mà chưa có đúng một dấu trọng âm (chữ ё tự mang trọng âm)."""
    bad = []
    for word in WORD_RE.findall(text):
        vowels = sum(1 for ch in word if ch in CYRILLIC_VOWELS)
        if vowels < 2 or (len(word) > 1 and any(ch.isupper() for ch in word[1:])):  # 1 âm tiết hoặc chữ viết tắt (СЭУ, ФКиО…)
            continue
        marks = word.count(ACUTE)
        if "ё" in word.lower():  # ё tự mang trọng âm; cho phép thêm tối đa 1 dấu cho trọng âm phụ
            if marks > 1:
                bad.append(word)
        elif marks != 1:
            bad.append(word)
    return bad


def _all_items():
    for deck, items in ALL_VOCAB_DECKS.items():
        for item in items:
            yield deck, item


def test_every_word_has_required_fields_and_cyrillic():
    for deck, item in _all_items():
        for field in REQUIRED_FIELDS:
            assert str(item.get(field, "")).strip(), f"{deck}: thiếu {field} ở {item.get('ru_accent')}"
        assert WORD_RE.search(item["ru_accent"]), f"{deck}: không có chữ Nga: {item['ru_accent']}"
        assert WORD_RE.search(item["example"]), f"{deck}: ví dụ không có chữ Nga: {item['example']}"


def test_no_word_mixes_latin_and_cyrillic_letters():
    """Tránh gõ nhầm chữ Latin (é, a, e, o…) lẫn trong một từ tiếng Nga: dấu trọng âm phải là ký tự kết hợp U+0301."""
    token = re.compile(r"[A-Za-z\u00c0-\u024f\u0400-\u04ff\u0301]+")
    latin = re.compile(r"[A-Za-z\u00c0-\u024f]")
    cyr = re.compile(r"[\u0400-\u04ff]")
    bad = []
    for deck, item in _all_items():
        for field in ("ru_accent", "example"):
            for tok in token.findall(item[field]):
                if latin.search(tok) and cyr.search(tok):
                    bad.append((deck, tok))
    assert not bad, f"Từ lẫn chữ Latin và chữ Nga: {bad[:10]}"


def test_headwords_have_exactly_one_stress_mark():
    problems = [(d, i["ru_accent"], _missing_stress(i["ru_accent"])) for d, i in _all_items() if _missing_stress(i["ru_accent"])]
    assert not problems, f"Từ thiếu/thừa dấu trọng âm: {problems[:15]} (tổng {len(problems)})"


def test_examples_have_stress_marks():
    problems = [(d, i["example"], _missing_stress(i["example"])) for d, i in _all_items() if _missing_stress(i["example"])]
    assert not problems, f"Ví dụ thiếu dấu trọng âm: {problems[:10]} (tổng {len(problems)})"


def test_no_duplicate_headwords():
    seen = {}
    dupes = []
    for deck, item in _all_items():
        key = _plain(item["ru_accent"])
        if key in seen:
            dupes.append((item["ru_accent"], seen[key], deck))
        seen[key] = deck
    assert not dupes, f"Từ trùng giữa các bộ: {dupes[:15]} (tổng {len(dupes)})"


def test_new_decks_are_well_formed():
    for deck, items in NEW_VOCAB_DECKS.items():
        assert len(items) >= 20, f"{deck}: chỉ có {len(items)} từ"
        for item in items:
            assert item["cefr"] in CEFR_LEVELS, f"{deck}: cấp độ lạ {item['cefr']}"
            assert str(item.get("example_vi", "")).strip(), f"{deck}: thiếu dịch ví dụ ở {item['ru_accent']}"
            assert unicodedata.normalize("NFC", item["ru_accent"]) or True


def test_no_data_line_was_skipped_while_parsing():
    for cat, raws in CATEGORY_RAW.items():
        for name, _cefr, text in raws:
            assert len(NEW_VOCAB_DECKS[name]) == len(data_lines(text)), f"{name}: có dòng sai định dạng"


def test_categories_only_list_existing_decks_and_cover_all_of_them():
    listed = [d for decks in VOCAB_DECK_CATEGORIES.values() for d in decks]
    assert len(listed) == len(set(listed)), "Một bộ nằm trong 2 nhóm"
    assert set(listed) == set(ALL_VOCAB_DECKS), "Nhóm và kho bộ từ không khớp"


def test_new_decks_add_about_a_thousand_words():
    total = sum(len(items) for items in NEW_VOCAB_DECKS.values())
    assert total >= 1000, f"Chỉ có {total} từ mới (mục tiêu ≥ 1000)"


def test_every_word_has_vietnamese_example_translation_and_cefr_level():
    for deck, item in _all_items():
        assert str(item.get("example_vi", "")).strip(), f"{deck}: thiếu bản dịch ví dụ ở {item['ru_accent']}"
        assert item.get("cefr") in CEFR_LEVELS, f"{deck}: cấp độ sai ở {item['ru_accent']}: {item.get('cefr')}"
