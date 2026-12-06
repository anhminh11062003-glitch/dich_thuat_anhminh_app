"""
Anh Minh Translate — Giao diện tab «Từ vựng & Ôn tập» (dành cho người mới: học thẻ, trắc nghiệm, thư viện & sổ).
"""

import csv
import io
import zlib
import math
import random
from uuid import uuid4
from functools import lru_cache
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

import streamlit as st

from data import ALL_VOCAB_DECKS, RUSSIAN_SLANG_DICT, VOCAB_DECK_CATEGORIES
from services import (
    parse_bulk_vocab_text,
    REVIEW_INTERVAL_DAYS,
    _generate_quiz_question,
    add_vocab_items_to_notebook,
    apply_quiz_srs_result,
    evaluate_russian_typing,
    compute_study_streak,
    deck_progress,
    export_vocab_to_anki_csv,
    generate_tts_audio,
    is_vocab_due_today,
    preview_review_days,
    rate_vocab_card,
    record_study_activity,
    search_vocab_items,
    remove_notebook_items,
    update_notebook_item,
)
from sound_fx import sfx_wav
from ui_components import esc, render_html, render_tts_audio

MY_CAT = "Sổ của tôi"
SLANG_CAT = "Từ lóng SV"
DECK_DUE = "Cần ôn hôm nay (Sổ cá nhân)"
DECK_ALL = "Tất cả từ trong sổ"
DECK_SLANG = "30 từ lóng sinh viên Nga"
TAG_DECK_PREFIX = "Nhãn: "
MODE_CARDS = "Học thẻ"
MODE_QUIZ = "Trắc nghiệm"
MODE_LIB = "Thư viện & sổ"

SRS_STATUS_LABELS: Dict[int, str] = {
    0: "Chưa nhớ",
    1: "Đang nhớ",
    2: "Thuộc kỹ",
    3: "Nhớ vững",
    4: "Thành thạo",
    5: "Nằm lòng",
}


def _srs_status_label(in_note: Optional[Dict[str, Any]]) -> str:
    if not in_note:
        return "Từ mới"
    lvl = max(0, int(in_note.get("level", 0) or 0))
    return SRS_STATUS_LABELS.get(min(lvl, max(SRS_STATUS_LABELS)), "Nằm lòng")


def _first_starter_deck() -> str:
    cats = list(VOCAB_DECK_CATEGORIES.values())
    return cats[0][0] if cats and cats[0] else next(iter(ALL_VOCAB_DECKS))


def _short(name: str) -> str:
    if name.startswith(TAG_DECK_PREFIX):
        return name[len(TAG_DECK_PREFIX):]
    return name.split(". ", 1)[-1]


def _tag_of(item: Dict[str, Any]) -> str:
    return str(item.get("tag", "") or "").strip()


def _tag_counts(saved_list: List[Dict[str, Any]]) -> Dict[str, int]:
    """Số từ theo từng nhãn môn/bài trong sổ, sắp xếp theo tên."""
    counts: Dict[str, int] = {}
    for v in saved_list:
        tag = _tag_of(v)
        if tag:
            counts[tag] = counts.get(tag, 0) + 1
    return dict(sorted(counts.items(), key=lambda kv: kv[0].casefold()))


def _tag_deck(tag: str) -> str:
    return TAG_DECK_PREFIX + tag


def _is_tag_deck(deck: str) -> bool:
    return deck.startswith(TAG_DECK_PREFIX)


def _tag_hue(tag: str) -> int:
    """Màu cố định cho mỗi nhãn để nhìn là nhận ra ngay."""
    return zlib.crc32(tag.encode("utf-8")) % 360


def _tag_pill_html(tag: str) -> str:
    h = _tag_hue(tag)
    return (
        f'<span style="display:inline-block;padding:1px 9px;margin-left:6px;border-radius:999px;'
        f'font-size:0.74rem;font-weight:600;line-height:1.5;color:inherit;'
        f'border:1px solid hsl({h} 55% 50%);background:hsl({h} 60% 50% / 0.16);">{esc(tag)}</span>'
    )


def _slang_deck() -> List[Dict[str, Any]]:
    return [
        {
            "ru_accent": f"{x['accent']} ({x['full']})",
            "pronunciation": "",
            "vi": x["vi"],
            "en": x["en"],
            "example": x.get("example", ""),
        }
        for x in RUSSIAN_SLANG_DICT
    ]


def _plain_key(text: Any) -> str:
    return str(text or "").replace("\u0301", "").strip().lower()


@lru_cache(maxsize=1)
def _library_index() -> Dict[str, Dict[str, Any]]:
    index: Dict[str, Dict[str, Any]] = {}
    for items in ALL_VOCAB_DECKS.values():
        for it in items:
            index.setdefault(_plain_key(it.get("ru_accent")), it)
    return index


def enrich_from_library(item: Dict[str, Any]) -> Dict[str, Any]:
    """Từ đã lưu trong sổ từ trước có thể thiếu bản dịch ví dụ / cấp độ → bổ sung từ kho (chỉ để hiển thị, không sửa dữ liệu đã lưu)."""
    ref = _library_index().get(_plain_key(item.get("ru_accent")))
    if not ref:
        return item
    out = dict(item)
    if not (out.get("pronunciation") or out.get("pronunciation_hint")) and ref.get("pronunciation"):
        out["pronunciation"] = ref["pronunciation"]
    for field in ("en", "example", "cefr"):
        if not out.get(field) and ref.get(field):
            out[field] = ref[field]
    same_example = _plain_key(out.get("example")) == _plain_key(ref.get("example"))
    if not out.get("example_vi") and ref.get("example_vi") and same_example:
        out["example_vi"] = ref["example_vi"]
    return out


def _category_of(deck_name: str) -> str:
    if deck_name in (DECK_DUE, DECK_ALL) or _is_tag_deck(deck_name):
        return MY_CAT
    if deck_name == DECK_SLANG:
        return SLANG_CAT
    for cat, names in VOCAB_DECK_CATEGORIES.items():
        if deck_name in names:
            return cat
    return next(iter(VOCAB_DECK_CATEGORIES))


def _decks_of(cat: str, saved_list: Optional[List[Dict[str, Any]]] = None) -> List[str]:
    if cat == MY_CAT:
        return [DECK_DUE, DECK_ALL, *[_tag_deck(t) for t in _tag_counts(saved_list or [])]]
    if cat == SLANG_CAT:
        return [DECK_SLANG]
    return list(VOCAB_DECK_CATEGORIES.get(cat, []))


def _deck_items(deck: str, saved_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if deck == DECK_DUE:
        return [v for v in saved_list if is_vocab_due_today(v)]
    if deck == DECK_ALL:
        return list(saved_list)
    if _is_tag_deck(deck):
        tag = _short(deck)
        return [v for v in saved_list if _tag_of(v) == tag]
    if deck == DECK_SLANG:
        return _slang_deck()
    return list(ALL_VOCAB_DECKS.get(deck, []))


def _select_deck(deck: str) -> None:
    st.session_state["selected_fc_deck"] = deck
    st.session_state["flashcard_index"] = 0
    st.session_state["flashcard_show_back"] = False


def _go_study(deck: str) -> None:
    _select_deck(deck)
    st.session_state["vocab_mode_pills"] = MODE_CARDS
    st.session_state["pill_fc_cat"] = _category_of(deck)


def _dismiss_welcome() -> None:
    st.session_state["vocab_welcome_dismissed"] = True


def _progress_bar_html(done: int, total: int) -> str:
    pct = int(round(100 * done / total)) if total else 0
    return f'<div class="deck-bar"><span style="width:{pct}%"></span></div>'


def _render_stats(saved_list: List[Dict[str, Any]], due_cnt: int) -> None:
    mastered_cnt = sum(1 for v in saved_list if v.get("mastered"))
    pct = int(round((mastered_cnt / len(saved_list)) * 100)) if saved_list else 0
    study_log = st.session_state.get("study_log") or {}
    streak = compute_study_streak(study_log)
    today_cnt = int(study_log.get(datetime.now().strftime("%Y-%m-%d"), 0) or 0)
    lib_index = _library_index()
    own_words = sum(1 for v in saved_list if _plain_key(v.get("ru_accent")) not in lib_index)  # từ của riêng bạn, không trùng kho
    tag_cnt = len(_tag_counts(saved_list))
    total_words = sum(len(v) for v in ALL_VOCAB_DECKS.values()) + len(RUSSIAN_SLANG_DICT) + own_words
    total_topics = len(ALL_VOCAB_DECKS) + tag_cnt
    mine_note = f" (gồm {own_words} từ riêng · {tag_cnt} nhãn môn/bài của bạn)" if own_words or tag_cnt else ""
    render_html(
        f"""
        <div class="stat-grid">
            <div class="stat-box"><div class="stat-num">{len(saved_list)}</div><div class="stat-lbl">Từ trong sổ cá nhân</div></div>
            <div class="stat-box"><div class="stat-num">{mastered_cnt} ({pct}%)</div><div class="stat-lbl">Đã thuộc kỹ</div></div>
            <div class="stat-box"><div class="stat-num">{due_cnt}</div><div class="stat-lbl">Cần ôn hôm nay</div></div>
            <div class="stat-box"><div class="stat-num">{streak} ngày</div><div class="stat-lbl">Chuỗi học · hôm nay {today_cnt} thẻ</div></div>
        </div>
        <div class="am-quick-label">Kho từ vựng: {total_words} từ · {total_topics} chủ đề{esc(mine_note)}</div>
        """
    )
    if study_log:
        last7 = [(datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(6, -1, -1)]
        with st.expander("Biểu đồ ôn tập 7 ngày gần nhất"):
            st.bar_chart({d[5:]: int(study_log.get(d, 0) or 0) for d in last7})


def _guide_steps_html() -> str:
    return """
        <div class="welcome-card">
            <div class="welcome-title">Mới bắt đầu? Làm theo 3 bước này</div>
            <div class="welcome-steps">
                <div><span class="am-step-no">1</span><span>Chọn một bộ từ theo chủ đề (đã chọn sẵn bộ dễ nhất cho bạn)</span></div>
                <div><span class="am-step-no">2</span><span>Đọc từ tiếng Nga, bấm <b>Lật thẻ</b> xem nghĩa rồi tự chấm mức nhớ</span></div>
                <div><span class="am-step-no">3</span><span>App tự lên lịch nhắc ôn đúng lúc bạn sắp quên</span></div>
            </div>
        </div>
        """


def _render_guide_expander() -> None:
    """Hướng dẫn luôn mở lại được (kể cả khi sổ đã có từ hoặc đã bấm «Ẩn hướng dẫn»)."""
    with st.expander("Hướng dẫn cách dùng tab Từ vựng"):
        render_html(_guide_steps_html())
        days = ", ".join(str(d) for d in REVIEW_INTERVAL_DAYS)
        st.markdown(
            "**Ba chế độ ở dòng viên thuốc phía dưới:**\n"
            "- **Học thẻ**: xem từ, bấm *Lật thẻ*, rồi chấm *Chưa nhớ / Hơi nhớ / Đã thuộc*. "
            "Từ chưa nhớ sẽ quay lại ngay hôm nay.\n"
            "- **Trắc nghiệm**: kiểm tra nhanh bằng 4 đáp án, chọn bộ từ muốn thi.\n"
            "- **Thư viện & sổ**: tìm từ trong cả kho, thêm vào sổ của bạn, xuất file CSV.\n\n"
            "**Đổi chủ đề:** mở ô *Đổi chủ đề / bộ từ* ở phía dưới, chọn nhóm rồi bấm *Học bộ này*.\n\n"
            f"**Lịch ôn:** khoảng cách giữa các lần ôn dài dần: sau {days} ngày."
        )


def _render_welcome(saved_list: List[Dict[str, Any]]) -> None:
    study_log = st.session_state.get("study_log") or {}
    if saved_list or study_log or st.session_state.get("vocab_welcome_dismissed"):
        _render_guide_expander()
        return
    starter = _first_starter_deck()
    render_html(_guide_steps_html())
    w1, w2 = st.columns([2, 1])
    with w1:
        st.button(f"Bắt đầu học: {_short(starter)}", type="primary", use_container_width=True,
                  key="btn_welcome_start", on_click=_go_study, args=(starter,))
    with w2:
        st.button("Ẩn hướng dẫn", use_container_width=True, key="btn_welcome_hide", on_click=_dismiss_welcome)


def _render_today(due_cnt: int) -> None:
    if due_cnt <= 0:
        return
    t1, t2 = st.columns([3, 1.3])
    with t1:
        render_html(f'<div class="today-strip">Hôm nay bạn có <b>{due_cnt} từ</b> đến hạn ôn. Ôn ngay để nhớ lâu hơn.</div>')
    with t2:
        st.button(f"Ôn {due_cnt} từ ngay", type="primary", use_container_width=True,
                  key="btn_review_due", on_click=_go_study, args=(DECK_DUE,))


def _render_deck_picker(saved_list: List[Dict[str, Any]], current_deck: str, key_prefix: str) -> None:
    """Chọn chủ đề 2 cấp: nhóm (viên thuốc) → bộ (thẻ có số từ và thanh tiến độ)."""
    cats = [MY_CAT] + list(VOCAB_DECK_CATEGORIES) + [SLANG_CAT]
    if st.session_state.get("pill_fc_cat") not in cats:
        st.session_state["pill_fc_cat"] = _category_of(current_deck)
    cat = st.radio("Nhóm chủ đề", options=cats, horizontal=True, label_visibility="collapsed", key="pill_fc_cat")
    decks = _decks_of(cat, saved_list)
    per_row = 3
    for row_start in range(0, len(decks), per_row):
        cols = st.columns(per_row)
        for col, deck in zip(cols, decks[row_start:row_start + per_row]):
            items = _deck_items(deck, saved_list)
            done, total = deck_progress(items, saved_list)
            is_sel = deck == current_deck
            with col:
                meta = f"{total} từ" + (f" · {done} đã thuộc" if total and deck not in (DECK_DUE, DECK_ALL) else "")
                edge = f' style="border-left:6px solid hsl({_tag_hue(_short(deck))} 60% 48%)"' if _is_tag_deck(deck) else ""
                render_html(
                    f"""
                    <div class="deck-card{' sel' if is_sel else ''}"{edge}>
                        <div class="deck-name">{esc(_short(deck))}</div>
                        <div class="deck-meta">{esc(meta)}</div>
                        {_progress_bar_html(done, total) if deck not in (DECK_DUE, DECK_ALL) else ''}
                    </div>
                    """
                )
                st.button("Đang học" if is_sel else "Học bộ này", key=f"{key_prefix}_{deck}",
                          type="primary" if is_sel else "secondary", use_container_width=True,
                          on_click=_select_deck, args=(deck,))


def _ordered(items: List[Dict[str, Any]], deck: str) -> List[Dict[str, Any]]:
    seed = (st.session_state.get("fc_seeds") or {}).get(deck)
    if seed is None:
        return items
    shuffled = list(items)
    random.Random(seed).shuffle(shuffled)
    return shuffled


def _toggle_shuffle(deck: str) -> None:
    seeds = st.session_state.setdefault("fc_seeds", {})
    if seeds.get(deck) is None:
        seeds[deck] = random.randint(1, 10**9)
    else:
        seeds[deck] = None
    st.session_state["flashcard_index"] = 0
    st.session_state["flashcard_show_back"] = False


def _flip() -> None:
    st.session_state["flashcard_show_back"] = not st.session_state["flashcard_show_back"]


def _step(delta: int, n: int) -> None:
    st.session_state["flashcard_index"] = (st.session_state["flashcard_index"] + delta) % max(1, n)
    st.session_state["flashcard_show_back"] = False


def _rate_and_next(card: Dict[str, Any], rating: int, advance: bool, n: int) -> None:
    if not rate_vocab_card(card, rating):
        return
    st.session_state["flashcard_show_back"] = False
    if advance:
        st.session_state["flashcard_index"] = (st.session_state["flashcard_index"] + 1) % max(1, n)


def _render_flashcards(saved_list: List[Dict[str, Any]], due_cnt: int, is_slow_tts: bool) -> None:
    deck = st.session_state.get("selected_fc_deck")
    valid_decks = set(ALL_VOCAB_DECKS) | {DECK_DUE, DECK_ALL, DECK_SLANG} | set(_decks_of(MY_CAT, saved_list))
    if deck not in valid_decks:
        deck = DECK_DUE if due_cnt > 0 else _first_starter_deck()
        _select_deck(deck)

    items = _ordered(_deck_items(deck, saved_list), deck)
    done, total = deck_progress(items, saved_list)
    h1, h2 = st.columns([3, 1.2])
    with h1:
        extra = "" if deck in (DECK_DUE, DECK_ALL) else f" · {done}/{total} từ đã thuộc"
        render_html(f'<div class="deck-now">Đang học: <b>{esc(_short(deck))}</b>{esc(extra)}</div>')
    with h2:
        shuffled = (st.session_state.get("fc_seeds") or {}).get(deck) is not None
        st.button("Về thứ tự gốc" if shuffled else "Xáo trộn thẻ", key="btn_fc_shuffle",
                  use_container_width=True, on_click=_toggle_shuffle, args=(deck,))

    with st.expander("Đổi chủ đề / bộ từ", expanded=False):
        _render_deck_picker(saved_list, deck, "pick")

    if not items:
        if deck == DECK_DUE and saved_list:
            st.success("Bạn đã ôn hết từ đến hạn hôm nay! Mở «Đổi chủ đề / bộ từ» để học thêm từ mới.")
        else:
            st.info("Bộ này đang trống. Mở «Đổi chủ đề / bộ từ» để chọn một bộ khác.")
        return

    idx = st.session_state["flashcard_index"] % len(items)
    raw_card = items[idx]
    card = enrich_from_library(raw_card)
    in_note = next((v for v in saved_list if v.get("ru_accent") == card.get("ru_accent")), None)
    status = _srs_status_label(in_note)

    pron = str(card.get("pronunciation") or card.get("pronunciation_hint") or "").strip()
    show_back = st.session_state["flashcard_show_back"]
    back_html = ""
    if show_back:
        pieces = [f'<div class="fc-vi">{esc(card.get("vi", ""))}</div>']
        if pron:
            pieces.append(f'<div class="fc-sub">Phiên âm: {esc(pron)}</div>')
        if card.get("en"):
            pieces.append(f'<div class="fc-sub">{esc(card["en"])}</div>')
        if card.get("example"):
            ex_vi = f'<div class="fc-sub" style="margin-top:2px;">→ {esc(card["example_vi"])}</div>' if card.get("example_vi") else ""
            pieces.append(f'<div class="fc-ex">VD: <i>{esc(card["example"])}</i></div>{ex_vi}')
        back_html = f'<div class="flashcard-back">{"".join(pieces)}</div>'
    else:
        back_html = '<div class="fc-hint">Đọc thử rồi bấm «Lật thẻ» để xem nghĩa, phiên âm &amp; ví dụ</div>'
    cefr = f' · {esc(card["cefr"])}' if card.get("cefr") else ""
    render_html(
        f"""
        <div class="flashcard-minimal">
            <div class="fc-count">Thẻ {idx + 1} / {len(items)} · {esc(status)}{cefr}</div>
            <div class="flashcard-word">{esc(card.get("ru_accent", ""))}</div>
            {back_html}
        </div>
        """
    )

    # Bố cục 2 hàng x 2 cột để nút Lật thẻ & Phát âm luôn nằm ngay dưới thẻ trên màn hình điện thoại
    p1, p2 = st.columns(2)
    with p1:
        st.button("Lật thẻ", key="fc_flip", type="primary", use_container_width=True, on_click=_flip)
    with p2:
        if st.button("Phát âm", key="fc_tts", use_container_width=True):
            ru_clean = str(card.get("ru_accent", "")).split("(")[0].replace("́", "").strip()
            ab = generate_tts_audio(ru_clean, "ru", slow=is_slow_tts)
            render_tts_audio(ab)
    n1, n2 = st.columns(2)
    with n1:
        st.button("← Thẻ trước", key="fc_prev", use_container_width=True, on_click=_step, args=(-1, len(items)))
    with n2:
        st.button("Thẻ tiếp →", key="fc_next", use_container_width=True, on_click=_step, args=(1, len(items)))

    if show_back:
        st.markdown('<div class="am-quick-label">Bạn nhớ từ này đến đâu? (app sẽ lên lịch ôn lại)</div>', unsafe_allow_html=True)
        advance = deck != DECK_DUE
        r1, r2, r3 = st.columns(3)
        base = in_note or card
        d1, d2 = preview_review_days(base, 1), preview_review_days(base, 2)
        with r1:
            st.button("Chưa nhớ · ôn lại hôm nay", key="rate_0", use_container_width=True,
                      on_click=_rate_and_next, args=(raw_card, 0, advance, len(items)))
        with r2:
            st.button(f"Hơi nhớ · sau {d1 or 1} ngày", key="rate_1", use_container_width=True,
                      on_click=_rate_and_next, args=(raw_card, 1, advance, len(items)))
        with r3:
            st.button(f"Đã thuộc · sau {d2 or 1} ngày", key="rate_2", type="primary", use_container_width=True,
                      on_click=_rate_and_next, args=(raw_card, 2, advance, len(items)))

    if deck not in (DECK_DUE, DECK_ALL, DECK_SLANG):
        if st.button(f"Thêm cả bộ ({len(items)} từ) vào sổ ôn tập", key="btn_save_all_deck", use_container_width=True):
            cnt = add_vocab_items_to_notebook(items)
            st.toast(f"Đã thêm {cnt} từ mới vào sổ." if cnt else "Cả bộ này đã có trong sổ.")

    with st.expander(f"Xem danh sách đầy đủ bộ này ({len(items)} từ)"):
        rows_preview = "".join(
            f"<tr><td><b>{esc(it.get('ru_accent',''))}</b>"
            + (f"<br/><span style='font-size:0.78rem;opacity:0.78;'>{esc(it.get('pronunciation') or it.get('pronunciation_hint') or '')}</span>" if (it.get("pronunciation") or it.get("pronunciation_hint")) else "")
            + f"</td><td>{esc(it.get('vi',''))}</td><td><i>{esc(it.get('example',''))}</i>"
            + (f"<br/><span style='font-size:0.8rem;opacity:0.8;'>{esc(it.get('example_vi',''))}</span>" if it.get("example_vi") else "")
            + "</td></tr>"
            for it in map(enrich_from_library, items)
        )
        render_html(
            f"""
            <div class="clean-card" style="padding:0;max-height:360px;overflow-y:auto;margin:4px 0;">
                <table class="clean-table" style="margin-top:0;">
                    <thead><tr><th>Tiếng Nga &amp; Phiên âm</th><th>Nghĩa tiếng Việt</th><th>Ví dụ</th></tr></thead>
                    <tbody>{rows_preview}</tbody>
                </table>
            </div>
            """
        )
        st.download_button(
            f"Tải bộ này ra CSV ({len(items)} từ)",
            data=export_vocab_to_anki_csv(items),
            file_name="bo_tu_vung.csv",
            mime="text/csv",
            use_container_width=True,
        )


_CONFETTI_COLORS = ("#35BE8E", "#F5B544", "#6C9EF8", "#F2709C", "#9B7BEA")


def _confetti_html(seed: int, pieces: int = 18) -> str:
    """Pháo giấy bắn ra từ huy hiệu «đúng» (chỉ dùng CSS; mỗi câu một kiểu khác nhau)."""
    rnd = random.Random(seed)
    parts = []
    for _ in range(pieces):
        ang = rnd.uniform(-math.pi, 0)  # bắn thành hình quạt hướng lên
        dist = rnd.uniform(80, 170)
        dx, dy = int(math.cos(ang) * dist), int(math.sin(ang) * dist)
        parts.append(
            f'<i style="--dx:{dx}px;--dy:{dy}px;--rot:{rnd.randint(-320, 320)}deg;'
            f'--c:{rnd.choice(_CONFETTI_COLORS)};--dl:{rnd.uniform(0, 0.12):.2f}s"></i>'
        )
    return f'<div class="qz-confetti">{"".join(parts)}</div>'


def _quiz_feedback_html(options: List[str], correct: str, chosen: str, summary: str, seed: int) -> str:
    """Hiệu ứng sau khi trả lời: đúng → huy hiệu bật lên + pháo giấy + nút đáp án sáng xanh; sai → khung rung + nút chọn sai đỏ."""
    is_ok = chosen == correct
    try:
        ok_i = options.index(correct)
    except ValueError:
        ok_i = -1
    def sel(i: int) -> str:  # đủ «nặng» để thắng quy tắc màu nút chung của app (div.stButton > button[kind=...])
        return f'div.st-key-quiz_opt_{i} div.stButton > button[kind="secondary"]'

    rules = []
    if ok_i >= 0:
        rules.append(
            f'{sel(ok_i)}{{background-color:#35BE8E !important;border-color:#35BE8E !important;'
            'opacity:1 !important;animation:qz-glow 1s ease-in-out 2;}'
            f'{sel(ok_i)} *{{color:#061323 !important;font-weight:700 !important;}}'
        )
    if not is_ok and chosen in options:
        bad_i = options.index(chosen)
        rules.append(
            f'{sel(bad_i)}{{background-color:rgba(229,72,77,.22) !important;border-color:#E5484D !important;'
            'opacity:1 !important;animation:qz-shake .55s ease-in-out both;}'
        )
    style = f"<style>{''.join(rules)}</style>" if rules else ""
    if is_ok:
        body = (
            '<div class="qz-fb qz-ok" role="status"><div class="qz-badge"><span class="qz-ring"></span>&#10003;</div>'
            f'<div><div class="qz-title">Chính xác!</div><div class="qz-sum">{esc(summary)}</div></div>'
            f'{_confetti_html(seed)}</div>'
        )
    else:
        body = (
            '<div class="qz-fb qz-bad" role="status"><div class="qz-badge">&#10005;</div>'
            f'<div><div class="qz-title">Chưa đúng, cố lên!</div><div class="qz-sum">Đáp án đúng: {esc(summary)}</div></div></div>'
        )
    return style + body


def _play_sfx(kind: str) -> None:
    """Phát âm thanh hiệu ứng ngay khi hiện kết quả; trình phát được ẩn đi (xem CSS .st-key-quiz_sfx)."""
    try:
        box = st.container(key="quiz_sfx")
    except TypeError:  # Streamlit cũ chưa hỗ trợ key cho container: vẫn phát, chỉ là thấy thanh trình phát
        box = st.container()
    with box:
        try:
            st.audio(sfx_wav(kind), format="audio/wav", autoplay=True)
        except TypeError:  # Streamlit cũ chưa có autoplay
            st.audio(sfx_wav(kind), format="audio/wav")


def _render_quiz(saved_list: List[Dict[str, Any]], is_slow_tts: bool) -> None:
    cats = [MY_CAT] + list(VOCAB_DECK_CATEGORIES) + [SLANG_CAT]
    default_cat = MY_CAT if len(saved_list) >= 4 else next(iter(VOCAB_DECK_CATEGORIES))
    if st.session_state.get("quiz_cat") not in cats:
        st.session_state["quiz_cat"] = default_cat

    qs1, qs2, qs3 = st.columns([1.3, 1.7, 0.9])
    with qs1:
        quiz_cat = st.selectbox("Chủ đề", options=cats, key="quiz_cat", label_visibility="collapsed")
    decks = _decks_of(quiz_cat)
    deck_options = [DECK_ALL, *_decks_of(MY_CAT, saved_list)[2:]] if quiz_cat == MY_CAT else decks
    if st.session_state.get("quiz_deck") not in deck_options:
        st.session_state["quiz_deck"] = deck_options[0]
    with qs2:
        quiz_deck = st.selectbox("Bộ từ", options=deck_options, key="quiz_deck",
                                 format_func=lambda d: _short(d), label_visibility="collapsed")
    with qs3:
        if st.button("Đặt lại điểm", key="btn_reset_quiz", use_container_width=True):
            st.session_state["quiz_score"] = 0
            st.session_state["quiz_total"] = 0
            st.session_state["current_quiz"] = None
            st.rerun()

    q_tot = st.session_state["quiz_total"]
    q_sc = st.session_state["quiz_score"]
    acc = int(round((q_sc / q_tot) * 100)) if q_tot else 0
    sc1, sc2 = st.columns([3, 1.3])
    with sc1:
        st.markdown(f'<div class="am-quick-label">Điểm: <b>{q_sc}/{q_tot}</b> ({acc}%)</div>', unsafe_allow_html=True)
    with sc2:
        st.toggle("Âm thanh", value=True, key="quiz_sound", help="Bật/tắt tiếng «ting» khi đúng và tiếng trầm khi sai.")

    quiz_dir_label = st.radio(
        "Chiều kiểm tra",
        options=["Nga → Việt", "Việt → Nga", "Việt → Gõ tiếng Nga", "Nghe âm thanh → Chọn nghĩa"],
        horizontal=True, label_visibility="collapsed", key="pill_quiz_dir",
    )
    q_dir = {
        "Việt → Nga": "vi_to_ru",
        "Việt → Gõ tiếng Nga": "vi_to_ru_type",
        "Nghe âm thanh → Chọn nghĩa": "audio_to_vi",
    }.get(quiz_dir_label, "ru_to_vi")

    if quiz_cat == MY_CAT and _is_tag_deck(quiz_deck):
        pool = _deck_items(quiz_deck, saved_list)
    elif quiz_cat == MY_CAT:
        due_pool = [v for v in saved_list if is_vocab_due_today(v)]
        pool = due_pool if len(due_pool) >= 4 else saved_list
    else:
        pool = _deck_items(quiz_deck, saved_list)

    if len(pool) < 4:
        st.info(f"«{_short(quiz_deck)}» mới có {len(pool)} từ (cần ít nhất 4 từ để tạo câu hỏi). "
                "Hãy chọn một chủ đề khác, hoặc học thêm thẻ để sổ của bạn có nhiều từ hơn.")
        return

    src_key = f"{quiz_cat}|{quiz_deck}"
    if (
        st.session_state.get("current_quiz") is None
        or st.session_state.get("last_quiz_dir") != q_dir
        or st.session_state.get("last_quiz_src") != src_key
    ):
        st.session_state["last_quiz_dir"] = q_dir
        st.session_state["last_quiz_src"] = src_key
        st.session_state["current_quiz"] = _generate_quiz_question(pool, q_dir)

    q = st.session_state["current_quiz"]
    if not q:
        return
    if q.get("mode") == "audio_to_vi":
        render_html(
            f"""
            <div class="clean-card" style="text-align:center;padding:22px;">
                <div class="fc-sub">{esc(q['sub_hint'])}</div>
                <div class="fc-vi">(Chữ tiếng Nga sẽ hiện sau khi bạn chọn đáp án)</div>
            </div>
            """
        )
        if st.button("Nghe từ cần đoán", key="btn_quiz_listen", type="primary", use_container_width=True):
            ab = generate_tts_audio(q.get("audio_text", ""), "ru", slow=is_slow_tts)
            render_tts_audio(ab)
    else:
        render_html(
            f"""
            <div class="clean-card" style="text-align:center;padding:24px;">
                <div class="fc-sub">{esc(q['sub_hint'])}</div>
                <div class="flashcard-word" style="margin-top:6px;">{esc(q['prompt'])}</div>
            </div>
            """
        )

    target_item = q.get("target_item") or {}
    target_key = str(target_item.get("ru_accent", "")).strip().lower()
    in_notebook_now = bool(target_key) and any(
        str(v.get("ru_accent", "")).strip().lower() == target_key for v in saved_list
    )

    if q.get("mode") == "vi_to_ru_type":
        with st.form("quiz_typing_form", clear_on_submit=False):
            typed_val = st.text_input(
                "Nhập từ tiếng Nga",
                key=f"quiz_type_input_{st.session_state['quiz_total']}",
                placeholder="Gõ từ tiếng Nga (ví dụ: корабль)...",
                disabled=q["answered"] is not None,
                label_visibility="collapsed",
            )
            submitted = st.form_submit_button(
                "Kiểm tra đáp án",
                type="primary",
                use_container_width=True,
                disabled=q["answered"] is not None,
            )
            if submitted and q["answered"] is None:
                is_right, hint_msg = evaluate_russian_typing(typed_val, q["correct"])
                q["answered"] = q["correct"] if is_right else (typed_val.strip() or "(bỏ trống)")
                q["typed_is_right"] = is_right
                q["typed_hint"] = hint_msg
                st.session_state["quiz_total"] += 1
                if is_right:
                    st.session_state["quiz_score"] += 1
                attempt_id = q.setdefault("attempt_id", uuid4().hex)
                day = datetime.now().strftime("%Y-%m-%d")
                if not record_study_activity(attempt_id, day):
                    pending = st.session_state.setdefault("pending_quiz_activity", {})
                    pending[attempt_id] = day
                if in_notebook_now:
                    q["srs_updated"] = apply_quiz_srs_result(
                        target_item, is_correct=is_right, operation_id=f"{attempt_id}:srs"
                    )
                st.rerun()
    else:
        for opt_i, opt in enumerate(q["options"]):
            if st.button(opt, key=f"quiz_opt_{opt_i}", use_container_width=True, disabled=q["answered"] is not None):
                q["answered"] = opt
                is_right = opt == q["correct"]
                st.session_state["quiz_total"] += 1
                if is_right:
                    st.session_state["quiz_score"] += 1
                attempt_id = q.setdefault("attempt_id", uuid4().hex)
                day = datetime.now().strftime("%Y-%m-%d")
                if not record_study_activity(attempt_id, day):
                    pending = st.session_state.setdefault("pending_quiz_activity", {})
                    pending[attempt_id] = day
                if in_notebook_now:
                    q["srs_updated"] = apply_quiz_srs_result(
                        target_item, is_correct=is_right, operation_id=f"{attempt_id}:srs"
                    )
                st.rerun()

    if q["answered"] is not None:
        is_right = bool(q.get("typed_is_right")) if q.get("mode") == "vi_to_ru_type" else (q["answered"] == q["correct"])
        if q.get("mode") == "audio_to_vi":
            pron_reveal = f" ({q['reveal_pron']})" if q.get("reveal_pron") else ""
            answer_summary = f"{q.get('reveal_ru', '')}{pron_reveal} = {q['correct']}"
        else:
            answer_summary = f"{q['prompt']} = {q['correct']}"
        render_html(_quiz_feedback_html(q["options"], q["correct"], q["answered"], answer_summary,
                                        seed=int(st.session_state.get("quiz_total", 0)) * 7919 + 13))
        if q.get("mode") == "vi_to_ru_type" and not is_right and q.get("typed_hint"):
            st.caption(f"Bạn nhập: `{q['answered']}` · {q['typed_hint']}")
        if q.get("srs_updated") is True:
            st.caption(
                "Đã nâng mức ôn tập của từ này trong sổ."
                if is_right
                else "Đã đặt lại lịch ôn hôm nay cho từ này trong sổ."
            )
        if st.session_state.get("quiz_sound", True) and not q.get("sfx_played"):
            q["sfx_played"] = True  # chỉ phát một lần cho mỗi câu, các lần chạy lại trang sau đó không phát lại
            _play_sfx("correct" if is_right else "wrong")
        can_save_wrong = (not is_right) and bool(target_item.get("ru_accent")) and (not in_notebook_now)
        if can_save_wrong:
            act_c1, act_c2 = st.columns([1.1, 1.4])
            with act_c1:
                if st.button("Câu tiếp theo", type="primary", key="btn_quiz_next", use_container_width=True):
                    st.session_state["current_quiz"] = _generate_quiz_question(pool, q_dir)
                    st.rerun()
            with act_c2:
                if st.button("+ Lưu từ hay nhầm vào sổ", key="btn_quiz_save_wrong", use_container_width=True):
                    added = add_vocab_items_to_notebook([target_item])
                    if added is not None:
                        st.toast("Đã lưu từ hay nhầm vào sổ ôn tập." if added else "Từ này đã có trong sổ.")
                        st.rerun()
        else:
            if st.button("Câu tiếp theo", type="primary", key="btn_quiz_next"):
                st.session_state["current_quiz"] = _generate_quiz_question(pool, q_dir)
                st.rerun()


def _go_quiz(deck: str) -> None:
    st.session_state["vocab_mode_pills"] = MODE_QUIZ
    st.session_state["quiz_cat"] = MY_CAT
    st.session_state["quiz_deck"] = deck
    st.session_state["current_quiz"] = None


def _render_tag_overview(saved_list: List[Dict[str, Any]]) -> None:
    """Bảng nhãn môn/bài: mỗi nhãn một thẻ màu riêng, số từ, tiến độ và nút Học thẻ / Trắc nghiệm."""
    counts = _tag_counts(saved_list)
    if not counts:
        return
    untagged = sum(1 for v in saved_list if not _tag_of(v))
    st.markdown("#### Môn / bài của tôi")
    st.caption(f"{len(counts)} nhãn · {len(saved_list) - untagged} từ đã gắn nhãn" + (f" · {untagged} từ chưa có nhãn" if untagged else ""))
    per_row = 3
    tags = list(counts)
    for start in range(0, len(tags), per_row):
        cols = st.columns(per_row)
        for col, tag in zip(cols, tags[start:start + per_row]):
            deck = _tag_deck(tag)
            items = _deck_items(deck, saved_list)
            done, total = deck_progress(items, saved_list)
            due = sum(1 for v in items if is_vocab_due_today(v))
            h = _tag_hue(tag)
            with col:
                render_html(
                    f"""
                    <div class="deck-card" style="border-left:6px solid hsl({h} 60% 48%)">
                        <div class="deck-name">{esc(tag)}</div>
                        <div class="deck-meta">{total} từ · {done} đã thuộc · {due} cần ôn</div>
                        {_progress_bar_html(done, total)}
                    </div>
                    """
                )
                b1, b2 = st.columns(2)
                with b1:
                    st.button("Học thẻ", key=f"tag_study_{tag}", use_container_width=True,
                              on_click=_go_study, args=(deck,))
                with b2:
                    st.button("Trắc nghiệm", key=f"tag_quiz_{tag}", use_container_width=True,
                              disabled=total < 4, help=None if total >= 4 else "Cần ít nhất 4 từ",
                              on_click=_go_quiz, args=(deck,))


def _render_my_notebook(saved_list: List[Dict[str, Any]]) -> None:
    # Streamlit không cho gán giá trị widget sau khi đã tạo trong cùng lượt chạy, nên đặt lại ở đầu lượt kế tiếp.
    if st.session_state.pop("_reset_bulk_text", False):
        st.session_state["bulk_text"] = ""
    if st.session_state.pop("_reset_del_confirm", False):
        st.session_state["del_all_confirm"] = False
    st.markdown("#### Sổ từ vựng của tôi")
    with st.expander("Thêm từ thủ công hoặc nhập từ file CSV"):
        with st.form("add_manual_vocab", clear_on_submit=True):
            m_ru = st.text_input("Tiếng Nga (kèm trọng âm)", placeholder="VD: осто́йчивость")
            m_vi = st.text_input("Nghĩa tiếng Việt", placeholder="VD: Tính ổn định (của tàu)")
            m_en = st.text_input("Tiếng Anh (tùy chọn)", placeholder="VD: stability")
            if st.form_submit_button("Thêm vào sổ", type="primary", use_container_width=True):
                if m_ru.strip() and m_vi.strip():
                    count = add_vocab_items_to_notebook([{"ru_accent": m_ru.strip(), "vi": m_vi.strip(), "en": m_en.strip()}])
                    if count is not None:
                        st.toast("Đã thêm từ vào sổ." if count else "Từ này đã có trong sổ.")
                        st.rerun()
        st.markdown("**Dán danh sách hàng loạt** (từ AI hoặc ghi chú)")
        bulk_tag = st.text_input("Gắn nhãn môn/bài (để tìm lại sau)", placeholder="VD: Lý thuyết tàu · Lab 1", key="bulk_tag")
        bulk_text = st.text_area(
            "Danh sách từ", height=160, key="bulk_text", label_visibility="collapsed",
            placeholder="Mỗi dòng một từ, dạng: Tiếng Nga — Tiếng Việt — Tiếng Anh (tùy chọn)\n"
                        "остойчивость — tính ổn định — stability\nметацентр | tâm nghiêng | metacenter",
        )
        parsed_bulk = parse_bulk_vocab_text(bulk_text, bulk_tag)
        if bulk_text.strip():
            st.caption(f"Nhận diện được {len(parsed_bulk)} từ." + (
                " Ví dụ: " + ", ".join(x["ru_accent"] for x in parsed_bulk[:3]) if parsed_bulk else
                " Kiểm tra lại định dạng (mỗi dòng: tiếng Nga — tiếng Việt)."))
        if st.button("Nhập danh sách vào sổ", key="bulk_import", disabled=not parsed_bulk, use_container_width=True):
            with st.spinner(f"Đang lưu {len(parsed_bulk)} từ vào sổ..."):
                cnt = add_vocab_items_to_notebook(parsed_bulk)
            if cnt is not None:
                st.session_state["bulk_import_msg"] = f"Đã thêm {cnt} từ mới" + (
                    f", bỏ qua {len(parsed_bulk) - cnt} từ đã có." if cnt < len(parsed_bulk) else ".")
                st.session_state["_reset_bulk_text"] = True  # xóa ở lượt chạy sau, trước khi tạo widget
                st.rerun()
        if st.session_state.get("bulk_import_msg"):
            st.success(st.session_state.pop("bulk_import_msg"))
        csv_up = st.file_uploader("Nhập danh sách từ file CSV (cột: Tiếng Nga, Tiếng Việt)", type=["csv"])
        if csv_up is not None and st.button("Nhập từ CSV vào sổ", use_container_width=True):
            try:
                decoded = csv_up.getvalue().decode("utf-8-sig")
                reader = csv.reader(io.StringIO(decoded))
                new_items = []
                for r_idx, row in enumerate(reader):
                    if len(row) >= 2 and not (r_idx == 0 and "tieng_nga" in row[0].lower()):
                        new_items.append({"ru_accent": row[0].strip(), "vi": row[1].strip(), "en": row[2].strip() if len(row) > 2 else ""})
                cnt = add_vocab_items_to_notebook(new_items)
                if cnt is not None:
                    st.toast(f"Đã nhập {cnt} từ mới từ CSV.")
                    st.rerun()
            except Exception as exc:
                st.error(f"Lỗi đọc CSV: {exc}")

    if not saved_list:
        st.caption("Sổ đang trống. Đánh giá thẻ ở chế độ «Học thẻ» hoặc bấm «+ Thêm» từ thư viện bên phải để từ vào sổ.")
        return

    tags = sorted({str(v.get("tag", "")).strip() for v in saved_list if str(v.get("tag", "")).strip()})
    f_c1, f_c2 = st.columns([1.6, 1.1])
    with f_c1:
        q_my = st.text_input("Tìm trong sổ của bạn", placeholder="Gõ tiếng Nga, tiếng Việt hoặc nhãn môn...", label_visibility="collapsed")
    with f_c2:
        my_filter = st.selectbox("Lọc", ["Tất cả", "Cần ôn hôm nay", "Đã thuộc"], label_visibility="collapsed")
    tag_filter = st.selectbox("Môn/bài", ["Tất cả nhãn", *tags], key="my_tag_filter") if tags else "Tất cả nhãn"

    filtered_my = []
    for i, v in enumerate(saved_list):
        if my_filter == "Cần ôn hôm nay" and not is_vocab_due_today(v):
            continue
        if my_filter == "Đã thuộc" and not v.get("mastered"):
            continue
        if tag_filter != "Tất cả nhãn" and str(v.get("tag", "")).strip() != tag_filter:
            continue
        if q_my.strip() and q_my.lower() not in " ".join(
            str(v.get(k, "")) for k in ("ru_accent", "vi", "en", "tag")
        ).lower():
            continue
        filtered_my.append((i, v))

    st.download_button(
        f"Xuất {len(saved_list)} từ ra CSV (Anki / Excel)",
        data=export_vocab_to_anki_csv(saved_list),
        file_name="tu_vung_anki.csv", mime="text/csv", use_container_width=True,
    )

    per_page = 20
    total_pages = max(1, (len(filtered_my) + per_page - 1) // per_page)
    cur_page = max(1, min(int(st.session_state.get("vocab_page", 1)), total_pages))
    st.session_state["vocab_page"] = cur_page
    start_i = (cur_page - 1) * per_page
    page_items = filtered_my[start_i:start_i + per_page]
    with st.expander("Xóa nhanh nhiều từ"):
        st.caption("Tích ô bên cạnh từng từ rồi bấm «Xóa các từ đã chọn», hoặc xóa cả danh sách đang lọc.")
        sel_words = [v["ru_accent"] for _, v in page_items if st.session_state.get(f"sel_v_{v['ru_accent']}")]
        d1, d2 = st.columns(2)
        with d1:
            if st.button(f"Xóa các từ đã chọn ({len(sel_words)})", key="del_selected",
                         disabled=not sel_words, use_container_width=True):
                with st.spinner("Đang xóa..."):
                    n = remove_notebook_items(sel_words)
                if n is not None:
                    for w in sel_words:
                        st.session_state.pop(f"sel_v_{w}", None)
                    st.toast(f"Đã xóa {n} từ khỏi sổ.")
                    st.rerun()
        with d2:
            scope = "đang lọc" if (tag_filter != "Tất cả nhãn" or q_my.strip() or my_filter != "Tất cả") else "trong sổ"
            confirm = st.checkbox(f"Xác nhận xóa {len(filtered_my)} từ {scope}", key="del_all_confirm")
            if st.button(f"Xóa {len(filtered_my)} từ {scope}", key="del_filtered",
                         disabled=not (confirm and filtered_my), use_container_width=True):
                with st.spinner(f"Đang xóa {len(filtered_my)} từ..."):
                    n = remove_notebook_items([v["ru_accent"] for _, v in filtered_my])
                if n is not None:
                    for _, fv in filtered_my:
                        st.session_state.pop(f"sel_v_{fv['ru_accent']}", None)
                    st.session_state["_reset_del_confirm"] = True
                    st.toast(f"Đã xóa {n} từ khỏi sổ.")
                    st.rerun()

    for orig_i, v in page_items:
        rc0, rc1, rc2, rc3 = st.columns([0.4, 3.2, 1.25, 0.65])
        with rc0:
            st.checkbox("Chọn", key=f"sel_v_{v['ru_accent']}", label_visibility="collapsed")
        with rc1:
            tag_html = _tag_pill_html(_tag_of(v)) if _tag_of(v) else ""
            st.markdown(f"**{esc(v['ru_accent'])}** — {esc(v['vi'])}{tag_html}", unsafe_allow_html=True)
        with rc2:
            if st.button("Đã thuộc" if v.get("mastered") else "Chưa thuộc", key=f"tog_v_{orig_i}", use_container_width=True):
                if update_notebook_item(v["ru_accent"], mastered=not v.get("mastered", False)):
                    st.rerun()
        with rc3:
            if st.button("×", key=f"del_v_{orig_i}", use_container_width=True):
                if update_notebook_item(v["ru_accent"]):
                    st.session_state.pop(f"sel_v_{v['ru_accent']}", None)
                    st.rerun()

    if total_pages > 1:
        pg1, pg2, pg3 = st.columns([1.2, 1.4, 1.2])
        with pg1:
            if st.button("← Trang trước", key="vocab_prev_page", disabled=cur_page <= 1, use_container_width=True):
                st.session_state["vocab_page"] = cur_page - 1
                st.rerun()
        with pg2:
            st.markdown(f"<div style='text-align:center;padding-top:6px;font-size:0.88rem;'>Trang {cur_page} / {total_pages}</div>", unsafe_allow_html=True)
        with pg3:
            if st.button("Trang sau →", key="vocab_next_page", disabled=cur_page >= total_pages, use_container_width=True):
                st.session_state["vocab_page"] = cur_page + 1
                st.rerun()


def _render_library(saved_list: List[Dict[str, Any]]) -> None:
    st.markdown("#### Tra cứu & thêm từ từ kho")
    cats = ["Tất cả"] + list(VOCAB_DECK_CATEGORIES) + [SLANG_CAT]
    c1, c2 = st.columns(2)
    with c1:
        lib_cat = st.selectbox("Nhóm", options=cats, key="lib_cat", label_visibility="collapsed")
    deck_opts = ["Tất cả bộ trong nhóm"] + (_decks_of(lib_cat) if lib_cat not in ("Tất cả",) else [])
    if st.session_state.get("lib_deck") not in deck_opts:
        st.session_state["lib_deck"] = deck_opts[0]
    with c2:
        lib_deck = st.selectbox("Bộ", options=deck_opts, key="lib_deck",
                                format_func=lambda d: d if d.startswith("Tất cả") else _short(d),
                                label_visibility="collapsed", disabled=lib_cat == "Tất cả")
    q_lib = st.text_input("Tìm từ", placeholder="Tìm tiếng Nga / Việt / Anh, VD: остойчивость, tích phân, thân tàu...",
                          label_visibility="collapsed", key="lib_search_q")

    if lib_cat == "Tất cả":
        pool = [it for d in ALL_VOCAB_DECKS.values() for it in d] + _slang_deck()
    elif lib_cat == SLANG_CAT:
        pool = _slang_deck()
    elif lib_deck.startswith("Tất cả"):
        pool = [it for d in _decks_of(lib_cat) for it in ALL_VOCAB_DECKS.get(d, [])]
    else:
        pool = list(ALL_VOCAB_DECKS.get(lib_deck, []))

    matched = search_vocab_items(pool, q_lib)
    have = {v.get("ru_accent") for v in saved_list}
    per_page = 30
    total_pages = max(1, (len(matched) + per_page - 1) // per_page)
    sig = (lib_cat, lib_deck, q_lib.strip().lower())
    if st.session_state.get("lib_sig") != sig:  # đổi bộ lọc/từ khóa thì quay về trang 1
        st.session_state["lib_sig"] = sig
        st.session_state["lib_page"] = 1
    cur_page = max(1, min(int(st.session_state.get("lib_page", 1)), total_pages))
    st.session_state["lib_page"] = cur_page
    start_i = (cur_page - 1) * per_page
    shown = matched[start_i:start_i + per_page]
    st.caption(f"Tìm thấy {len(matched)} từ" + (
        f" · hiển thị {start_i + 1}–{start_i + len(shown)}" if len(matched) > per_page else ""))
    new_matches = [x for x in matched if x.get("ru_accent") not in have]
    if new_matches and (q_lib.strip() or (lib_cat not in ("Tất cả", SLANG_CAT) and not lib_deck.startswith("Tất cả"))):
        label = "Thêm cả bộ" if not q_lib.strip() else "Thêm tất cả kết quả"
        if st.button(f"{label} ({len(new_matches)} từ chưa có) vào sổ", key="lib_add_all", use_container_width=True):
            cnt = add_vocab_items_to_notebook(new_matches)
            if cnt is not None:
                st.toast(f"Đã thêm {cnt} từ mới vào sổ." if cnt else "Tất cả đã có trong sổ.")
                st.rerun()
    for i, x in enumerate(shown):
        r1, r2 = st.columns([4, 1.1])
        with r1:
            pron = x.get("pronunciation") or ""
            sub = f"<br/><span style='font-size:0.78rem;opacity:0.78;'>{esc(pron)}</span>" if pron else ""
            st.markdown(f"**{x.get('ru_accent','')}** — {x.get('vi','')}{sub}", unsafe_allow_html=True)
        with r2:
            added = x.get("ru_accent") in have
            if st.button("Đã có" if added else "+ Thêm", key=f"lib_add_{cur_page}_{i}", disabled=added, use_container_width=True):
                count = add_vocab_items_to_notebook([x])
                if count is not None:
                    st.toast("Đã thêm từ vào sổ." if count else "Từ này đã có trong sổ.")
                    st.rerun()

    if total_pages > 1:
        pg1, pg2, pg3 = st.columns([1.2, 1.4, 1.2])
        with pg1:
            if st.button("← Trang trước", key="lib_prev_page", disabled=cur_page <= 1, use_container_width=True):
                st.session_state["lib_page"] = cur_page - 1
                st.rerun()
        with pg2:
            st.markdown(f"<div style='text-align:center;padding-top:6px;font-size:0.88rem;'>Trang {cur_page} / {total_pages}</div>", unsafe_allow_html=True)
        with pg3:
            if st.button("Trang sau →", key="lib_next_page", disabled=cur_page >= total_pages, use_container_width=True):
                st.session_state["lib_page"] = cur_page + 1
                st.rerun()


def render_vocab_and_practice_tab() -> None:
    saved_list: List[Dict[str, Any]] = st.session_state["saved_vocab_notebook"]
    due_cnt = sum(1 for v in saved_list if is_vocab_due_today(v))
    is_slow_tts = bool(st.session_state.get("tts_slow_mode", False))

    if not st.session_state.get("auth_username"):
        st.markdown(
            '<div class="am-quick-label">Bạn có thể học ngay. Đăng nhập (mũi tên « » ở góc trên bên trái) để lưu tiến độ và đồng bộ mọi thiết bị.</div>',
            unsafe_allow_html=True,
        )

    pending = st.session_state.get("pending_quiz_activity", {})
    if pending:
        st.warning(f"{len(pending)} lượt trắc nghiệm chưa được lưu.")
        if st.button("Thử lưu lại lượt trắc nghiệm", key="retry_quiz_activity"):
            saved = False
            for attempt_id, day in list(pending.items()):
                if record_study_activity(attempt_id, day):
                    pending.pop(attempt_id)
                    saved = True
                else:
                    break
            if saved:
                st.rerun()

    _render_welcome(saved_list)
    _render_today(due_cnt)
    _render_stats(saved_list, due_cnt)

    mode = st.radio("Chế độ học", options=[MODE_CARDS, MODE_QUIZ, MODE_LIB], horizontal=True,
                    label_visibility="collapsed", key="vocab_mode_pills")
    if mode == MODE_CARDS:
        _render_flashcards(saved_list, due_cnt, is_slow_tts)
    elif mode == MODE_QUIZ:
        _render_quiz(saved_list, is_slow_tts)
    else:
        _render_tag_overview(saved_list)
        col_left, col_right = st.columns([1.05, 1.15])
        with col_left:
            _render_my_notebook(saved_list)
        with col_right:
            _render_library(saved_list)
