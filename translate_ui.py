"""
Anh Minh Translate — Tab «Dịch nhanh» (chỉ ra bản dịch) và trình sửa hồ sơ học cho tab «Dịch & Học».
Mọi khóa widget/session của tab Dịch nhanh có tiền tố `quick_` để không đụng độ với tab Dịch & Học.
"""

from datetime import datetime
import hashlib
import re
import time
from typing import Any, Dict, Optional

import streamlit as st

from data import DIRECTION_OPTIONS, DIRECTION_SHORT_LABELS
from services import (
    DEFAULT_LEARNER_PROFILE,
    LEARNER_LEVELS,
    MAX_UPLOAD_EXTRACT_CHARS,
    TRANSLATION_DOMAIN_OPTIONS,
    _last_error_hint,
    call_gemini_quick_translate,
    classify_input_type,
    clean_api_key,
    delete_translation_history_entry,
    extract_text_from_uploaded_doc,
    fallback_fast_translate,
    filter_translation_history,
    generate_tts_audio,
    get_learner_profile,
    history_for_mode,
    normalize_learner_profile,
    resolve_effective_direction,
    save_learner_profile,
    save_translation_history,
)
from ui_components import esc, render_copy_button, render_html, render_tts_audio

_CYRILLIC = re.compile(r"[а-яА-ЯёЁ]")
_LANG_LABELS = {"ru": "Tiếng Nga", "vi": "Tiếng Việt", "en": "Tiếng Anh"}
# Chỉ lưu phần cần thiết của bản dịch nhanh vào lịch sử để tài khoản không phình to.
_QUICK_HISTORY_FIELDS = (
    "input_kind", "effective_dir", "main_translation", "ru_version", "vi_version", "en_version",
    "translation_complete", "translation_failures", "mode",
)


# ---------------------------------------------------------------------------
# Hồ sơ học (dùng ở tab Dịch & Học)
# ---------------------------------------------------------------------------

def _profile_fingerprint(profile: Dict[str, str]) -> str:
    raw = f"{profile['level']}|{profile['domain']}|{profile['goal']}"
    return hashlib.md5(raw.encode("utf-8")).hexdigest()[:8]


def _save_profile_from_form(level_key: str, domain_key: str, goal_key: str) -> None:
    """Chạy trước lần rerun kế tiếp nên được phép đặt lại khóa widget ngữ cảnh dịch."""
    profile = normalize_learner_profile(
        {
            "level": st.session_state.get(level_key),
            "domain": st.session_state.get(domain_key),
            "goal": st.session_state.get(goal_key),
        }
    )
    if save_learner_profile(profile):
        st.session_state["domain_select"] = profile["domain"]
        st.session_state["quick_domain_select"] = profile["domain"]
        st.toast("Đã lưu hồ sơ học. Ngữ pháp và từ vựng sẽ được chọn theo hồ sơ này.")


def render_learner_profile_editor() -> Dict[str, str]:
    """Hồ sơ học (trình độ CEFR, lĩnh vực, mục tiêu) dùng để cá nhân hóa ngữ pháp và từ vựng. Trả về hồ sơ hiện tại."""
    profile = get_learner_profile()
    label = f"Hồ sơ học của bạn · {profile['level']} · {TRANSLATION_DOMAIN_OPTIONS[profile['domain']]}"
    fp = _profile_fingerprint(profile)  # đổi khi hồ sơ đổi (đăng nhập, lưu) để các ô nhập lấy lại giá trị mới
    level_key, domain_key, goal_key = f"lp_level_{fp}", f"lp_domain_{fp}", f"lp_goal_{fp}"
    with st.expander(label, expanded=False):
        st.caption(
            "Ngữ pháp quan trọng và từ vựng mới được chọn theo hồ sơ này; từ bạn đã có trong sổ ôn tập sẽ tự ẩn."
        )
        with st.form(f"learner_profile_form_{fp}"):
            domain_keys = list(TRANSLATION_DOMAIN_OPTIONS.keys())
            c1, c2 = st.columns(2)
            with c1:
                st.selectbox(
                    "Trình độ tiếng Nga (CEFR)",
                    options=list(LEARNER_LEVELS),
                    index=LEARNER_LEVELS.index(profile["level"]),
                    key=level_key,
                    help="A0–A1: người mới (giải thích ngắn, có cách đọc). A2 trở lên: giải thích chuyên sâu.",
                )
            with c2:
                st.selectbox(
                    "Lĩnh vực quan tâm",
                    options=domain_keys,
                    index=domain_keys.index(profile["domain"]),
                    format_func=lambda k: TRANSLATION_DOMAIN_OPTIONS[k],
                    key=domain_key,
                )
            st.text_input(
                "Mục tiêu học (tùy chọn)",
                value=profile["goal"],
                max_chars=80,
                placeholder="vd: đọc giáo trình thủy động lực, thi TРКИ B1...",
                key=goal_key,
            )
            st.form_submit_button(
                "Lưu hồ sơ",
                type="primary",
                on_click=_save_profile_from_form,
                args=(level_key, domain_key, goal_key),
            )
        if not st.session_state.get("auth_username"):
            st.caption("Bạn chưa đăng nhập nên hồ sơ chỉ được giữ trong phiên này. Đăng nhập để lưu vào tài khoản.")
    return profile


# ---------------------------------------------------------------------------
# Tab «Dịch nhanh»
# ---------------------------------------------------------------------------

def _swap_quick_direction() -> None:
    current = st.session_state.get("pill_quick_dir")
    st.session_state["pill_quick_dir"] = DIRECTION_OPTIONS[2] if current == DIRECTION_OPTIONS[1] else DIRECTION_OPTIONS[1]


def _clear_quick_input() -> None:
    st.session_state["quick_input_text"] = ""


def _request_quick_retry() -> None:
    st.session_state["quick_retry_requested"] = True


def _slim_quick_result(result: Dict[str, Any]) -> Dict[str, Any]:
    return {k: result[k] for k in _QUICK_HISTORY_FIELDS if k in result}


def _quick_badge(model_used: str, elapsed: float) -> str:
    if model_used == "Cache":
        return "Gemini · bộ nhớ đệm"
    return f"Gemini · {model_used} · {elapsed:.2f}s"


def _run_quick_translation(source_text: str, direction: str, api_key: str, domain: str) -> None:
    effective_dir = resolve_effective_direction(source_text, direction)
    result: Optional[Dict[str, Any]] = None
    badge = ""

    if api_key:
        with st.spinner("Đang dịch..."):
            result, err, elapsed, model_used = call_gemini_quick_translate(
                api_key, source_text, effective_dir, domain_context=domain
            )
        if result:
            badge = _quick_badge(model_used, elapsed)
        elif err:
            st.warning(f"Gemini API chưa phản hồi ({err}). Tạm dùng bộ dịch miễn phí.")

    if not result:
        started = time.perf_counter()
        with st.spinner("Đang dịch..."):
            result = fallback_fast_translate(source_text, effective_dir, fast=True)
        badge = f"Bộ dịch miễn phí · {time.perf_counter() - started:.2f}s"

    result["mode"] = "quick"
    st.session_state["quick_last_result"] = result
    st.session_state["quick_meta_badge"] = badge
    st.session_state["quick_last_request"] = (source_text, direction)

    if result.get("translation_complete", True):
        entry = {
            "time": datetime.now().strftime("%H:%M %d/%m"),
            "preview": source_text.strip()[:120],
            "full_source": source_text.strip(),
            "result": _slim_quick_result(result),
            "meta_badge": badge,
            "mode": "quick",
        }
        if not save_translation_history(entry):
            st.warning("Chưa lưu được bản dịch vào lịch sử." + _last_error_hint())


def render_quick_result(res: Dict[str, Any], meta_badge: str, is_dark: bool = False) -> None:
    """Kết quả Dịch nhanh: chỉ bản dịch + sao chép/nghe/chuyển sang phân tích sâu."""
    for lang, (failed, total) in (res.get("translation_failures") or {}).items():
        detail = f" ({failed}/{total} đoạn)" if total else ""
        st.warning(f"{_LANG_LABELS.get(lang, lang)} chưa dịch xong{detail}.")
    if not res.get("translation_complete", True):
        return

    main_trans = str(res.get("main_translation") or "")
    eff_dir = res.get("effective_dir", "")
    header_left = f"Dịch nhanh · {DIRECTION_SHORT_LABELS.get(eff_dir, eff_dir)}" if eff_dir else "Dịch nhanh"
    render_html(
        f"""
        <div class="clean-card">
            <div class="clean-label">
                <span>{esc(header_left)}</span>
                <span>{esc(meta_badge)}</span>
            </div>
            <div class="clean-result-text am-hero-{esc(res.get('input_kind', ''))}">{esc(main_trans)}</div>
        </div>
        """
    )

    three_way = eff_dir == DIRECTION_OPTIONS[3]
    c_copy, c_tts, c_deep, _ = st.columns([1.2, 1.1, 1.7, 2.6])
    with c_copy:
        render_copy_button(main_trans, "Sao chép", "quick_cp", is_dark=is_dark)
    with c_tts:
        if st.button("Nghe", key="quick_tts_btn", use_container_width=True):
            if three_way:
                tts_text, tts_lang = str(res.get("ru_version") or ""), "ru"
            else:
                tts_text, tts_lang = main_trans, ("ru" if _CYRILLIC.search(main_trans) else "vi")
            audio = generate_tts_audio(
                tts_text.replace("́", ""), tts_lang, slow=bool(st.session_state.get("tts_slow_mode", False))
            )
            render_tts_audio(audio)
    with c_deep:
        request = st.session_state.get("quick_last_request")
        if request and st.button(
            "Phân tích sâu →",
            key="quick_to_study_btn",
            use_container_width=True,
            help="Chép văn bản sang tab «Dịch & Học» để xem ngữ pháp và từ vựng mới",
        ):
            st.session_state["pending_input_text"] = request[0]
            st.toast("Đã chép sang tab «Dịch & Học». Mở tab đó rồi bấm «Dịch & Phân tích».")


def _render_quick_history() -> None:
    history = history_for_mode(st.session_state.get("translation_history", []), "quick")
    if not history:
        return
    with st.expander(f"Lịch sử dịch nhanh ({len(history)})"):
        query = st.text_input(
            "Tìm trong lịch sử dịch nhanh",
            key="quick_hist_search_q",
            placeholder="Tìm nhanh theo từ khóa tiếng Nga hoặc tiếng Việt...",
            label_visibility="collapsed",
        )
        matched = filter_translation_history(history, query)
        if not matched:
            st.caption("Không tìm thấy bản dịch phù hợp với từ khóa này.")
        for idx, item in enumerate(matched[:20]):
            h1, h2, h3 = st.columns([4.4, 1.0, 0.8])
            with h1:
                st.markdown(f"`{item.get('time', '')}` · {item.get('preview', '')}")
            with h2:
                if st.button("Mở lại", key=f"qh_open_{idx}", use_container_width=True):
                    st.session_state["quick_pending_input"] = item.get("full_source", "")
                    st.session_state["quick_last_result"] = item.get("result") or {}
                    st.session_state["quick_meta_badge"] = item.get("meta_badge", "")
                    st.session_state.pop("quick_last_request", None)
                    st.rerun()
            with h3:
                if st.button("Xóa", key=f"qh_del_{idx}", use_container_width=True):
                    if delete_translation_history_entry(item.get("time", ""), item.get("full_source", ""), mode="quick"):
                        st.toast("Đã xóa mục khỏi lịch sử dịch nhanh.")
                        st.rerun()
                    else:
                        st.warning("Chưa xóa được mục này. Hãy thử lại.")


def render_quick_tab(api_key: str, is_dark: bool = False) -> None:
    """Tab «Dịch nhanh»: nhập → bấm dịch → chỉ nhận bản dịch. Không dùng và không trừ lượt dùng thử chung."""
    clean_key = clean_api_key(api_key)
    if "pill_quick_dir" not in st.session_state:
        st.session_state["pill_quick_dir"] = st.session_state.get("selected_direction", DIRECTION_OPTIONS[0])
    if "quick_pending_input" in st.session_state:
        st.session_state["quick_input_text"] = st.session_state.pop("quick_pending_input")

    with st.container(border=True):
        render_html('<div class="am-step"><span class="am-step-no">01</span>Chiều dịch</div>')
        dir_c1, dir_c2 = st.columns([8, 1])
        with dir_c1:
            direction = st.radio(
                "Chiều dịch nhanh",
                options=DIRECTION_OPTIONS,
                horizontal=True,
                label_visibility="collapsed",
                key="pill_quick_dir",
                format_func=lambda d: DIRECTION_SHORT_LABELS.get(d, d),
            )
        with dir_c2:
            st.button(
                "⇄", key="quick_swap_dir", use_container_width=True,
                help="Đổi chiều dịch Nga ⇄ Việt", on_click=_swap_quick_direction,
            )

        render_html('<div class="am-step"><span class="am-step-no">02</span>Nội dung cần dịch</div>')
        source_text = st.text_area(
            "Nội dung cần dịch nhanh",
            key="quick_input_text",
            height=145,
            label_visibility="collapsed",
            placeholder="Dán hoặc gõ nội dung (tiếng Nga hay tiếng Việt đều tự nhận diện) để nhận ngay bản dịch...",
        )

        with st.expander("Hoặc tải tệp tài liệu (.docx, .pdf, .txt, .md) để dịch", expanded=False):
            uploaded = st.file_uploader(
                "Chọn tệp tài liệu để dịch nhanh",
                type=["docx", "pdf", "txt", "md"],
                key="quick_doc_uploader",
                label_visibility="collapsed",
            )
            if uploaded is not None and st.button("Trích xuất văn bản vào ô dịch", key="quick_extract_doc", use_container_width=True):
                extracted, doc_err = extract_text_from_uploaded_doc(uploaded)
                if doc_err:
                    st.error(doc_err)
                elif not extracted or not extracted.strip():
                    st.warning("Tệp không có nội dung văn bản để dịch.")
                else:
                    if len(extracted) > MAX_UPLOAD_EXTRACT_CHARS:
                        extracted = extracted[:MAX_UPLOAD_EXTRACT_CHARS].rstrip()
                        st.toast(f"Tệp khá dài — đã trích xuất {MAX_UPLOAD_EXTRACT_CHARS:,} ký tự đầu tiên.")
                    else:
                        st.toast(f"Đã nạp nội dung từ {uploaded.name}.")
                    st.session_state["quick_pending_input"] = extracted
                    st.rerun()

        if not source_text.strip() and not st.session_state.get("quick_last_result"):
            st.markdown('<div class="am-quick-label">Thử nhanh một ví dụ:</div>', unsafe_allow_html=True)
            samples = ["Привет, как дела?", "корабль", "Спасибо большое", "Tôi đang học tiếng Nga"]
            for col, (idx, text) in zip(st.columns(len(samples)), enumerate(samples)):
                with col:
                    if st.button(text, key=f"qt_sample_{idx}", use_container_width=True):
                        st.session_state["quick_pending_input"] = text
                        st.rerun()

        render_html('<div class="am-step"><span class="am-step-no">03</span>Ngữ cảnh &amp; dịch</div>')
        domain_keys = list(TRANSLATION_DOMAIN_OPTIONS.keys())
        cur_domain = st.session_state.get("translation_domain", DEFAULT_LEARNER_PROFILE["domain"])
        b0, b1, b2, b3 = st.columns([1.9, 1.5, 1.0, 2.6])
        with b0:
            domain = st.selectbox(
                "Ngữ cảnh dịch nhanh",
                options=domain_keys,
                index=domain_keys.index(cur_domain) if cur_domain in domain_keys else 0,
                format_func=lambda k: f"Ngữ cảnh: {TRANSLATION_DOMAIN_OPTIONS[k]}",
                label_visibility="collapsed",
                key="quick_domain_select",
            )
        with b1:
            translate_clicked = st.button("Dịch nhanh", key="quick_translate_btn", type="primary", use_container_width=True)
        with b2:
            st.button("Xóa", key="quick_clear_btn", use_container_width=True, on_click=_clear_quick_input)
        with b3:
            if source_text.strip():
                kinds = {"word": "Từ / Cụm ngắn", "sentence": "Câu", "paragraph": "Đoạn văn"}
                eff_preview = resolve_effective_direction(source_text, direction)
                st.caption(f"{kinds[classify_input_type(source_text)]} · {DIRECTION_SHORT_LABELS.get(eff_preview, eff_preview)} · {len(source_text.split())} từ")
            elif clean_key:
                st.caption("Đang dùng Gemini API Key của bạn.")
            else:
                st.caption("Không cần đăng nhập · thêm Gemini API Key để dịch chuẩn hơn.")

    retry_clicked = st.session_state.pop("quick_retry_requested", False)
    if translate_clicked or retry_clicked:
        if not source_text.strip():
            st.warning("Vui lòng nhập nội dung cần dịch.")
        else:
            _run_quick_translation(source_text, direction, clean_key, domain)

    result = st.session_state.get("quick_last_result")
    if result:
        if result.get("translation_failures") and st.session_state.get("quick_last_request") == (source_text, direction):
            st.button("Thử dịch lại", key="quick_retry_btn", on_click=_request_quick_retry)
        render_quick_result(result, st.session_state.get("quick_meta_badge", ""), is_dark=is_dark)

    _render_quick_history()
