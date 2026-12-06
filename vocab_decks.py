"""Các bộ từ vựng mở rộng (từ số 13 trở đi), gom theo 4 nhóm chủ đề.

Mỗi bộ được viết dưới dạng văn bản, mỗi dòng là một từ, các trường ngăn bằng dấu "|":

    từ tiếng Nga (có dấu trọng âm) | phiên âm kiểu Việt | nghĩa tiếng Việt | nghĩa tiếng Anh | ví dụ tiếng Nga | dịch ví dụ [| cấp độ CEFR]

Nếu dòng không ghi cấp độ thì dùng cấp độ mặc định của cả bộ. Phần nội dung nằm trong các file
`vocab_daily.py`, `vocab_basic.py`, `vocab_study.py`, `vocab_tech.py` để dễ rà soát từng nhóm.
"""
from __future__ import annotations

import logging
from typing import Dict, List, Tuple

logger = logging.getLogger("anhminh")

# (tên bộ, cấp độ mặc định, nội dung văn bản)
RawDeck = Tuple[str, str, str]

FIELD_NAMES = ("ru_accent", "pronunciation", "vi", "en", "example", "example_vi")


def data_lines(text: str) -> List[str]:
    """Các dòng dữ liệu của một bộ (bỏ dòng trống và dòng chú thích bắt đầu bằng #)."""
    return [ln.strip() for ln in text.strip().splitlines() if ln.strip() and not ln.strip().startswith("#")]


def parse_deck(text: str, default_cefr: str) -> List[Dict[str, str]]:
    """Đọc văn bản của một bộ thành danh sách từ. Dòng sai định dạng bị bỏ qua (và ghi log)."""
    items: List[Dict[str, str]] = []
    for line in data_lines(text):
        parts = [p.strip() for p in line.split("|")]
        if len(parts) not in (6, 7) or not all(parts[:6]):
            logger.warning("Bỏ qua dòng từ vựng sai định dạng: %s", line[:60])
            continue
        item = dict(zip(FIELD_NAMES, parts[:6]))
        item["cefr"] = parts[6] if len(parts) == 7 and parts[6] else default_cefr
        items.append(item)
    return items


def build_decks(raw_decks: List[RawDeck]) -> Dict[str, List[Dict[str, str]]]:
    return {name: parse_deck(text, cefr) for name, cefr, text in raw_decks}


# Nhóm → danh sách bộ thô. Mỗi module nội dung tự đăng ký bộ của mình vào đây.
from vocab_daily import DECKS_RAW as _DAILY  # noqa: E402

CATEGORY_RAW: Dict[str, List[RawDeck]] = {
    "Đời sống hằng ngày": _DAILY,
}

try:  # các nhóm còn lại được thêm dần
    from vocab_basic import DECKS_RAW as _BASIC  # noqa: E402
    CATEGORY_RAW["Giao tiếp cơ bản"] = _BASIC
except ImportError:  # pragma: no cover
    pass
try:
    from vocab_study import DECKS_RAW as _STUDY  # noqa: E402
    CATEGORY_RAW["Học tập & thi cử"] = _STUDY
except ImportError:  # pragma: no cover
    pass
try:
    from vocab_tech import DECKS_RAW as _TECH  # noqa: E402
    CATEGORY_RAW["Chuyên ngành mở rộng"] = _TECH
except ImportError:  # pragma: no cover
    pass

NEW_VOCAB_DECKS: Dict[str, List[Dict[str, str]]] = {}
NEW_VOCAB_CATEGORIES: Dict[str, List[str]] = {}
for _cat, _raws in CATEGORY_RAW.items():
    _built = build_decks(_raws)
    NEW_VOCAB_DECKS.update(_built)
    NEW_VOCAB_CATEGORIES[_cat] = list(_built)
