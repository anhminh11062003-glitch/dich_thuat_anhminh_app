"""
Anh Minh Translate — Các thành phần giao diện (CSS, thẻ kết quả dịch, ôn tập & cẩm nang)
Tác giả: Mai Văn Minh — Sinh viên năm 4, Chuyên ngành Đóng tàu, СПбГМТУ (Xanh-Petecbua)
"""

import base64
import csv
from datetime import datetime, timedelta
import hashlib
import html
import io
import json
from pathlib import Path
import random
import re
from typing import Any, Dict, List, Optional, Tuple

import streamlit as st
import streamlit.components.v1 as components

try:
    import extra_streamlit_components as stx
except Exception:
    stx = None

from data import (
    ALL_VOCAB_DECKS,
    FIXED_AUTHOR_AVATAR_BASE64_OR_URL,
    KNOWLEDGE_HUB_CONTENT,
    KNOWLEDGE_HUB_TOPICS,
    RUSSIAN_ALPHABET_SAMPLES,
    RUSSIAN_CASES_DRILL_BANK,
    RUSSIAN_SLANG_DICT,
    SESSION_TOKEN_TTL_DAYS,
    STARTER_VOCAB_DECKS,
    VOCAB_DECK_CATEGORIES,
)
from services import (
    DEFAULT_AUTHOR_PASSWORD,
    _get_browser_cookie,
    _generate_quiz_question,
    add_vocab_items_to_notebook,
    create_admin_token,
    compute_study_streak,
    create_session_token,
    export_vocab_to_anki_csv,
    generate_tts_audio,
    is_vocab_due_today,
    save_account_fields,
    verify_admin_token,
)


def esc(text: Any) -> str:
    if text is None:
        return ""
    return html.escape(str(text), quote=True)


def render_html(html_str: str) -> None:
    cleaned_lines = [line.strip() for line in html_str.splitlines() if line.strip()]
    st.markdown("\n".join(cleaned_lines), unsafe_allow_html=True)


def render_tts_audio(audio_bytes: Optional[bytes], *, autoplay: bool = True) -> None:
    """Phát âm thanh MP3 một chạm (ưu tiên autoplay, tương thích ngược Streamlit cũ)."""
    if not audio_bytes:
        return
    if autoplay:
        try:
            st.audio(audio_bytes, format="audio/mp3", autoplay=True)
            return
        except TypeError:
            pass
    st.audio(audio_bytes, format="audio/mp3")


def get_author_monogram_svg_uri() -> str:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">
      <rect width="120" height="120" rx="60" fill="#18181B"/>
      <text x="60" y="72" text-anchor="middle" font-family="Inter, -apple-system, sans-serif" font-size="42" font-weight="600" fill="#FAF9F6" letter-spacing="-1">MM</text>
    </svg>"""
    b64 = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{b64}"


@st.cache_data(show_spinner=False)
def get_author_avatar_data_uri() -> str:
    if FIXED_AUTHOR_AVATAR_BASE64_OR_URL.strip():
        val = FIXED_AUTHOR_AVATAR_BASE64_OR_URL.strip()
        if val.startswith(("http://", "https://", "data:image/")):
            return val
        return f"data:image/jpeg;base64,{val}"

    candidate_names = [
        "avatar.png", "avatar.jpg", "avatar.jpeg", "avatar.webp",
        "minh.png", "minh.jpg", "minh.jpeg", "author.png", "author.jpg",
    ]
    base_dir = Path(__file__).parent if "__file__" in globals() else Path(".")
    for name in candidate_names:
        for folder in (base_dir, Path(".")):
            p = folder / name
            if p.exists() and p.is_file():
                try:
                    raw = p.read_bytes()
                    ext = p.suffix.lower().replace(".", "")
                    mime = f"image/{'jpeg' if ext in ('jpg', 'jpeg') else ext}"
                    b64 = base64.b64encode(raw).decode("utf-8")
                    return f"data:{mime};base64,{b64}"
                except Exception:
                    pass
    return get_author_monogram_svg_uri()


def render_copy_button(text_to_copy: str, label: str = "Sao chép", key_suffix: str = "", is_dark: bool = False) -> None:
    if not text_to_copy:
        return
    safe_js_text = json.dumps(text_to_copy, ensure_ascii=False)
    safe_label = esc(label)
    btn_id = f"cp_{hashlib.md5((key_suffix + text_to_copy[:30]).encode('utf-8')).hexdigest()[:10]}"
    bg = "#0E2139" if is_dark else "#FBF8F1"
    fg = "#EFE7D4" if is_dark else "#0B1A2E"
    bd = "#61799C" if is_dark else "#857B69"
    done_bg = "#35BE8E"
    done_fg = "#061323"
    components.html(
        f"""
        <!DOCTYPE html>
        <html>
        <body style="margin:0;padding:0;background:transparent;overflow:hidden;">
            <button id="{btn_id}" onclick="copyNow()" style="
                font-family: 'Be Vietnam Pro', 'Noto Sans', -apple-system, BlinkMacSystemFont, sans-serif;
                background: {bg};
                color: {fg};
                border: 1px solid {bd};
                border-radius: 10px;
                width: 100%;
                height: 40px;
                font-size: 14px;
                font-weight: 500;
                cursor: pointer;
            ">{safe_label}</button>
            <script>
            function copyNow() {{
                const text = {safe_js_text};
                const btn = document.getElementById("{btn_id}");
                const done = () => {{
                    btn.innerText = "Đã sao chép";
                    btn.style.background = "{done_bg}";
                    btn.style.color = "{done_fg}";
                    btn.style.borderColor = "{done_bg}";
                    setTimeout(() => {{
                        btn.innerText = {json.dumps(label, ensure_ascii=False)};
                        btn.style.background = "{bg}";
                        btn.style.color = "{fg}";
                        btn.style.borderColor = "{bd}";
                    }}, 1500);
                }};
                if (navigator.clipboard && navigator.clipboard.writeText) {{
                    navigator.clipboard.writeText(text).then(done).catch(() => fallback(text, done));
                }} else {{
                    fallback(text, done);
                }}
            }}
            function fallback(text, cb) {{
                const ta = document.createElement("textarea");
                ta.value = text;
                ta.style.position = "fixed";
                ta.style.opacity = "0";
                document.body.appendChild(ta);
                ta.select();
                try {{ document.execCommand("copy"); cb(); }} catch (e) {{}}
                document.body.removeChild(ta);
            }}
            </script>
        </body>
        </html>
        """,
        height=44,
    )


def get_cookie_manager() -> Any:
    """Khởi tạo CookieManager (extra-streamlit-components) để đọc/ghi Cookie thật trên Streamlit Cloud."""
    if stx is None:
        return None
    try:
        return stx.CookieManager(key="am_cookie_mgr")
    except Exception:
        return None


def save_remembered_login(username: str, token_version: int = 1, cookie_manager: Any = None) -> None:
    """Lưu ghi nhớ đăng nhập cục bộ trên trình duyệt bằng Cookie thật (am_rtok) + fallback localStorage."""
    tok = create_session_token(username, token_version=token_version)
    if cookie_manager is not None:
        try:
            cookie_manager.set(
                "am_rtok",
                tok,
                expires_at=datetime.now() + timedelta(days=SESSION_TOKEN_TTL_DAYS),
                key="set_am_rtok",
            )
        except Exception:
            pass
    safe_tok = json.dumps(tok)
    max_age = SESSION_TOKEN_TTL_DAYS * 86400
    components.html(
        f"""
        <script>
        (function() {{
            const t = {safe_tok};
            const isHttps = (location.protocol === "https:");
            const sec = isHttps ? "; Secure" : "";
            const c = "am_rtok=" + encodeURIComponent(t) + "; path=/; max-age={max_age}; SameSite=Lax" + sec;
            for (const w of [window.top, window.parent, window]) {{
                try {{ if (w && w.localStorage) w.localStorage.setItem("am_remember_token", t); }} catch (e) {{}}
                try {{ if (w && w.document) w.document.cookie = c; }} catch (e) {{}}
            }}
        }})();
        </script>
        """,
        height=0,
    )


def clear_remembered_login(cookie_manager: Any = None) -> None:
    if cookie_manager is not None:
        try:
            cookie_manager.delete("am_rtok", key="del_am_rtok")
        except Exception:
            pass
    components.html(
        """
        <script>
        (function() {
            const c = "am_rtok=; path=/; max-age=0; SameSite=Lax";
            const cSec = "am_rtok=; path=/; max-age=0; SameSite=Lax; Secure";
            for (const w of [window.top, window.parent, window]) {
                try { if (w && w.localStorage) w.localStorage.removeItem("am_remember_token"); } catch (e) {}
                try { if (w && w.document) { w.document.cookie = c; w.document.cookie = cSec; } } catch (e) {}
            }
        })();
        </script>
        """,
        height=0,
    )


def save_remembered_admin(cookie_manager: Any = None) -> None:
    """Lưu cố định quyền Tác giả trên thiết bị bằng Cookie thật (am_atok), localStorage và đồng bộ tài khoản."""
    if not DEFAULT_AUTHOR_PASSWORD:
        return
    atok = create_admin_token()
    if cookie_manager is not None:
        try:
            cookie_manager.set(
                "am_atok",
                atok,
                expires_at=datetime.now() + timedelta(days=30),
                key="set_am_atok",
            )
        except Exception:
            pass
    try:
        if verify_admin_token(_get_browser_cookie("am_atok")):
            if "a" in st.query_params:
                del st.query_params["a"]
        else:
            st.query_params["a"] = atok
    except Exception:
        pass
    if st.session_state.get("auth_username"):
        save_account_fields(is_author_admin=bool(st.session_state.get("is_author_admin")))
    safe_atok = json.dumps(atok)
    components.html(
        f"""
        <script>
        (function() {{
            const a = {safe_atok};
            const isHttps = (location.protocol === "https:");
            const sec = isHttps ? "; Secure" : "";
            const c = "am_atok=" + encodeURIComponent(a) + "; path=/; max-age=2592000; SameSite=Lax" + sec;
            for (const w of [window.top, window.parent, window]) {{
                try {{ if (w && w.localStorage) w.localStorage.setItem("am_admin_token", a); }} catch (e) {{}}
                try {{ if (w && w.document) w.document.cookie = c; }} catch (e) {{}}
            }}
        }})();
        </script>
        """,
        height=0,
    )


def clear_remembered_admin(cookie_manager: Any = None) -> None:
    if cookie_manager is not None:
        try:
            cookie_manager.delete("am_atok", key="del_am_atok")
        except Exception:
            pass
    try:
        if "a" in st.query_params:
            del st.query_params["a"]
    except Exception:
        pass
    if st.session_state.get("auth_username"):
        save_account_fields(is_author_admin=bool(st.session_state.get("is_author_admin")))
    components.html(
        """
        <script>
        (function() {
            const c = "am_atok=; path=/; max-age=0; SameSite=Lax";
            const cSec = "am_atok=; path=/; max-age=0; SameSite=Lax; Secure";
            for (const w of [window.top, window.parent, window]) {
                try { if (w && w.localStorage) w.localStorage.removeItem("am_admin_token"); } catch (e) {}
                try { if (w && w.document) { w.document.cookie = c; w.document.cookie = cSec; } } catch (e) {}
            }
        })();
        </script>
        """,
        height=0,
    )


def bootstrap_remembered_tokens_js(need_user: bool = True, need_admin: bool = True) -> None:
    """Đọc lại token đăng nhập & token tác giả từ localStorage/Cookie khi mở lại link gốc."""
    components.html(
        f"""
        <script>
        (function() {{
            function readStore(key) {{
                for (const w of [window.top, window.parent, window]) {{
                    try {{
                        const v = w && w.localStorage && w.localStorage.getItem(key);
                        if (v) return v;
                    }} catch (e) {{}}
                }}
                return "";
            }}
            function readCookie(name) {{
                for (const w of [window.top, window.parent, window]) {{
                    try {{
                        const raw = (w && w.document && w.document.cookie) || "";
                        for (const part of raw.split(";")) {{
                            const kv = part.trim().split("=");
                            if (kv[0] === name && kv[1]) return decodeURIComponent(kv.slice(1).join("="));
                        }}
                    }} catch (e) {{}}
                }}
                return "";
            }}
            let targetWin = null;
            for (const w of [window.top, window.parent]) {{
                try {{ if (w && w.location && w.location.href) {{ targetWin = w; break; }} }} catch (e) {{}}
            }}
            if (!targetWin) return;
            try {{
                const url = new URL(targetWin.location.href);
                let changed = false;
                if ({'true' if need_user else 'false'}) {{
                    const t = readStore("am_remember_token") || readCookie("am_rtok");
                    if (t && t.includes(".") && url.searchParams.get("s") !== t) {{
                        url.searchParams.set("s", t);
                        changed = true;
                    }}
                }}
                if ({'true' if need_admin else 'false'}) {{
                    const a = readStore("am_admin_token") || readCookie("am_atok");
                    if (a && a.length >= 16 && url.searchParams.get("a") !== a) {{
                        url.searchParams.set("a", a);
                        changed = true;
                    }}
                }}
                const lastTry = parseInt(sessionStorage.getItem("am_tok_sync_ts") || "0", 10);
                if (changed && (Date.now() - lastTry > 2000)) {{
                    sessionStorage.setItem("am_tok_sync_ts", String(Date.now()));
                    targetWin.location.replace(url.toString());
                }}
            }} catch (e) {{}}
        }})();
        </script>
        """,
        height=0,
    )


def inject_theme_css(is_author_admin: bool = False, theme_mode: str = "light") -> None:
    hide_admin_chrome = ""
    if not is_author_admin:
        hide_admin_chrome = """
        [data-testid="stToolbarActions"],
        [data-testid="stAppDeployButton"],
        .stAppDeployButton,
        [data-testid="stMainMenu"],
        #MainMenu,
        [data-testid="manage-app-button"],
        .viewerBadge_container__r5tak,
        .viewerBadge_link__qRIco,
        .styles_viewerBadge__CvC9N,
        a[href*="github.com"],
        footer {
            display: none !important;
            visibility: hidden !important;
        }
        """

    # Bảng màu & chuyển động lấy theo trang tham chiếu nhatanh.ai: giấy kem / xanh navy + điểm nhấn ngọc bích.
    if theme_mode == "dark":
        c_scheme = "dark"
        bg_page = "#061323"
        bg_surface = "#0E2139"
        bg_subtle = "#0B1C31"
        bg_sidebar = "#0B1C31"
        text_main = "#EFE7D4"
        text_sub = "#9EABBC"
        text_muted = "#8391A5"
        border_light = "#1E3350"
        border_strong = "#61799C"
        btn_pri_bg = "#35BE8E"
        btn_pri_fg = "#061323"
        btn_pri_hover = "#6EE7B7"
        btn_sec_bg = "#0E2139"
        btn_sec_fg = "#EFE7D4"
        btn_sec_hover = "#1E3350"
        link_color = "#5ED3A7"
        accent = "#35BE8E"
        accent_ink = "#5ED3A7"
        accent_soft = "rgba(53,190,142,0.30)"
        danger = "#FF7A7A"
        danger_soft = "rgba(255,122,122,0.16)"
        hl_band = "rgba(53,190,142,0.50)"
        dots = "rgba(239,231,212,0.07)"
        shadow = "rgba(0,0,0,0.45)"
    else:
        c_scheme = "light"
        bg_page = "#F4EEE1"
        bg_surface = "#FBF8F1"
        bg_subtle = "#EBE3D0"
        bg_sidebar = "#EBE3D0"
        text_main = "#0B1A2E"
        text_sub = "#4A576B"
        text_muted = "#66728A"
        border_light = "#D9CFB9"
        border_strong = "#857B69"
        btn_pri_bg = "#35BE8E"
        btn_pri_fg = "#061323"
        btn_pri_hover = "#6EE7B7"
        btn_sec_bg = "#FBF8F1"
        btn_sec_fg = "#0B1A2E"
        btn_sec_hover = "#EBE3D0"
        link_color = "#0E7556"
        accent = "#35BE8E"
        accent_ink = "#0E7556"
        accent_soft = "rgba(53,190,142,0.28)"
        danger = "#D64545"
        danger_soft = "rgba(214,69,69,0.12)"
        hl_band = "rgba(53,190,142,0.50)"
        dots = "rgba(11,26,46,0.07)"
        shadow = "rgba(11,26,46,0.22)"

    render_html(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,600;9..144,700&family=JetBrains+Mono:wght@500;600&family=Noto+Sans:wght@400;500;600;700&family=Noto+Serif:wght@600;700&display=swap');

        {hide_admin_chrome}

        :root {{ color-scheme: {c_scheme} !important; }}

        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{
            background-color: {bg_page} !important;
            color: {text_main} !important;
            font-family: 'Be Vietnam Pro', 'Noto Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        }}

        span:not([data-testid="stIconMaterial"]):not(.material-icons),
        p, div, label, li, td, th, h1, h2, h3, h4, h5, h6 {{
            font-family: 'Be Vietnam Pro', 'Noto Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        }}

        span[data-testid="stIconMaterial"], .material-icons, span[role="img"][translate="no"] {{
            font-family: 'Material Symbols Rounded', 'Material Icons' !important;
        }}

        .main .block-container {{
            max-width: 960px !important;
            padding-top: 1.6rem !important;
            padding-bottom: 3rem !important;
        }}

        [data-testid="stAppViewContainer"] p,
        [data-testid="stAppViewContainer"] label,
        [data-testid="stAppViewContainer"] h1,
        [data-testid="stAppViewContainer"] h2,
        [data-testid="stAppViewContainer"] h3,
        [data-testid="stAppViewContainer"] h4,
        [data-testid="stMain"] p,
        [data-testid="stMain"] label,
        [data-testid="stMain"] span:not([data-testid="stIconMaterial"]),
        [data-testid="stMain"] li,
        [data-testid="stMain"] strong,
        [data-testid="stMain"] b,
        .main p, .main label, .main h1, .main h2, .main h3, .main h4,
        div[data-testid="stWidgetLabel"] p,
        div[data-testid="stMarkdownContainer"] p,
        div[data-testid="stMarkdownContainer"] li,
        div[data-testid="stRadio"] label,
        div[data-testid="stRadio"] p,
        div[data-testid="stCheckbox"] label,
        div[data-testid="stCheckbox"] p {{
            color: {text_main} !important;
        }}

        [data-testid="stMain"] code,
        section[data-testid="stSidebar"] code {{
            background-color: {bg_subtle} !important;
            color: {text_main} !important;
            border: 1px solid {border_strong} !important;
            padding: 1px 5px !important;
            border-radius: 5px !important;
        }}

        div[data-testid="stAlert"],
        div[data-testid="stAlertContainer"],
        div[role="alert"],
        div[data-baseweb="notification"] {{
            background-color: {bg_subtle} !important;
            border: 1px solid {border_strong} !important;
            border-radius: 10px !important;
            color: {text_main} !important;
        }}
        div[data-testid="stAlert"] *,
        div[data-testid="stAlertContainer"] *,
        div[role="alert"] *,
        div[data-baseweb="notification"] * {{
            color: {text_main} !important;
        }}
        div[data-testid="stToast"] {{
            background-color: {bg_surface} !important;
            border: 1px solid {border_strong} !important;
            color: {text_main} !important;
        }}
        div[data-testid="stToast"] * {{
            color: {text_main} !important;
        }}

        [data-testid="stMain"] a {{
            color: {link_color} !important;
        }}

        div[data-testid="stCaptionContainer"] p {{
            color: {text_sub} !important;
            font-size: 0.85rem !important;
        }}

        section[data-testid="stSidebar"] {{
            background-color: {bg_sidebar} !important;
            border-right: 1px solid {border_light} !important;
        }}
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] h4,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] li {{
            color: {text_main} !important;
        }}
        section[data-testid="stSidebar"] a {{ color: {link_color} !important; }}

        textarea, input[type="text"], input[type="password"] {{
            background-color: {bg_surface} !important;
            color: {text_main} !important;
            -webkit-text-fill-color: {text_main} !important;
            caret-color: {text_main} !important;
            border: 1px solid {border_strong} !important;
            border-radius: 10px !important;
            font-size: 0.98rem !important;
            line-height: 1.6 !important;
        }}
        textarea:focus, input[type="text"]:focus, input[type="password"]:focus {{
            border-color: {text_main} !important;
            box-shadow: 0 0 0 1px {text_main} !important;
        }}
        textarea::placeholder, input::placeholder {{
            color: {text_muted} !important;
            -webkit-text-fill-color: {text_muted} !important;
            opacity: 1 !important;
        }}

        div[data-baseweb="input"], div[data-baseweb="base-input"], div[data-baseweb="textarea"] {{
            background-color: {bg_surface} !important;
            border-color: {border_strong} !important;
            border-radius: 10px !important;
        }}
        div[data-baseweb="input"] button,
        div[data-testid="stTextInput"] button {{
            background-color: {bg_surface} !important;
            color: {text_main} !important;
            border: none !important;
        }}
        div[data-baseweb="input"] button svg,
        div[data-testid="stTextInput"] button svg {{
            fill: {text_main} !important;
            color: {text_main} !important;
        }}

        div[data-baseweb="select"] > div {{
            background-color: {bg_surface} !important;
            border: 1px solid {border_strong} !important;
            border-radius: 10px !important;
            color: {text_main} !important;
        }}
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] svg {{
            color: {text_main} !important;
            fill: {text_main} !important;
        }}
        div[data-baseweb="popover"] ul,
        div[data-baseweb="menu"],
        ul[data-testid="stSelectboxVirtualDropdown"] {{
            background-color: {bg_surface} !important;
            border: 1px solid {border_strong} !important;
            border-radius: 10px !important;
        }}
        div[data-baseweb="popover"] li,
        div[data-baseweb="menu"] li {{
            background-color: {bg_surface} !important;
            color: {text_main} !important;
        }}
        div[data-baseweb="popover"] li:hover,
        div[data-baseweb="menu"] li:hover {{
            background-color: {bg_subtle} !important;
        }}

        div.stButton > button[kind="primary"],
        div.stFormSubmitButton > button[kind="primary"],
        div[data-testid="stFormSubmitButton"] button,
        div.stDownloadButton > button[kind="primary"] {{
            background-color: {btn_pri_bg} !important;
            color: {btn_pri_fg} !important;
            border: 1px solid {btn_pri_bg} !important;
            border-radius: 9px !important;
            padding: 0.52rem 1.15rem !important;
            font-weight: 600 !important;
            font-size: 0.92rem !important;
            box-shadow: none !important;
        }}
        div.stButton > button[kind="primary"] *,
        div.stFormSubmitButton > button[kind="primary"] *,
        div[data-testid="stFormSubmitButton"] button *,
        div.stDownloadButton > button[kind="primary"] * {{
            color: {btn_pri_fg} !important;
        }}
        div.stButton > button[kind="primary"]:hover {{ background-color: {btn_pri_hover} !important; }}

        div.stButton > button[kind="secondary"],
        div.stDownloadButton > button[kind="secondary"],
        div.stFormSubmitButton > button[kind="secondary"] {{
            background-color: {btn_sec_bg} !important;
            color: {btn_sec_fg} !important;
            border: 1px solid {border_strong} !important;
            border-radius: 9px !important;
            padding: 0.5rem 1.05rem !important;
            font-weight: 500 !important;
            font-size: 0.9rem !important;
            box-shadow: none !important;
        }}
        div.stButton > button[kind="secondary"] *,
        div.stDownloadButton > button[kind="secondary"] * {{
            color: {btn_sec_fg} !important;
        }}
        div.stButton > button[kind="secondary"]:hover,
        div.stDownloadButton > button[kind="secondary"]:hover {{ background-color: {btn_sec_hover} !important; }}

        /* ===== Thanh tab chính: dạng thanh phân đoạn (segmented) ===== */
        div[data-testid="stTabs"] div[role="tablist"] {{
            display: flex !important;
            flex-wrap: nowrap;
            gap: 6px;
            padding: 5px !important;
            margin-bottom: 14px;
            background: {bg_subtle};
            border: 1px solid {border_light} !important;
            border-radius: 999px;
            overflow-x: auto;
            scrollbar-width: none;
        }}
        div[data-testid="stTabs"] div[role="tablist"]::-webkit-scrollbar {{ display: none; }}
        div[data-testid="stTabs"] div[data-baseweb="tab-highlight"],
        div[data-testid="stTabs"] div[data-baseweb="tab-border"],
        div[data-testid="stTabs"] div[data-testid="stTab"] > div:not([data-testid="stMarkdownContainer"]) {{
            display: none !important;
        }}
        div[data-testid="stTabs"] div[data-testid="stTab"], div[data-testid="stTabs"] button[data-baseweb="tab"] {{
            flex: 1 1 0;
            min-width: max-content;
            display: flex; align-items: center; justify-content: center;
            padding: 11px 22px !important;
            background: transparent !important;
            border: none !important;
            border-radius: 999px !important;
            box-shadow: none !important;
            cursor: pointer;
            white-space: nowrap;
            transition: background-color .25s var(--am-ease), box-shadow .3s var(--am-ease), transform .35s var(--am-spring);
        }}
        div[data-testid="stTabs"] div[data-testid="stTab"] p, div[data-testid="stTabs"] button[data-baseweb="tab"] p {{
            color: {text_sub} !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
            margin: 0 !important;
            white-space: nowrap;
        }}
        div[data-testid="stTabs"] div[data-testid="stTab"]:hover, div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {{ background: {bg_surface} !important; transform: translateY(-1px); }}
        div[data-testid="stTabs"] div[data-testid="stTab"][aria-selected="true"], div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {{
            background: {accent} !important;
            box-shadow: 0 10px 22px -12px {accent} !important;
        }}
        div[data-testid="stTabs"] div[data-testid="stTab"][aria-selected="true"] p, div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] p {{ color: #061323 !important; }}

        /* Tab phụ (trong kết quả dịch): nhỏ gọn hơn */
        div[data-testid="stTabPanel"] div[role="tablist"] {{
            background: transparent; border: none !important; padding: 0 0 4px 0 !important;
            border-bottom: 1px solid {border_light} !important; border-radius: 0; gap: 4px;
        }}
        div[data-testid="stTabPanel"] div[data-testid="stTabs"] div[data-testid="stTab"], div[data-testid="stTabPanel"] button[data-baseweb="tab"] {{
            flex: 0 0 auto; padding: 7px 14px !important; border: 1px solid transparent !important;
        }}
        div[data-testid="stTabPanel"] div[data-testid="stTab"] p, div[data-testid="stTabPanel"] button[data-baseweb="tab"] p {{
            font-size: 0.86rem !important;
        }}

        div[data-testid="stExpander"] {{
            background-color: {bg_surface} !important;
            border: 1px solid {border_light} !important;
            border-radius: 10px !important;
        }}
        div[data-testid="stExpander"] details,
        div[data-testid="stExpander"] summary,
        div[data-testid="stExpander"] details[open] > summary {{
            background-color: {bg_surface} !important;
            color: {text_main} !important;
        }}
        div[data-testid="stExpander"] summary:hover {{
            background-color: {bg_subtle} !important;
        }}
        div[data-testid="stExpander"] summary p,
        div[data-testid="stExpander"] summary span,
        div[data-testid="stExpander"] summary svg {{
            color: {text_main} !important;
            fill: {text_main} !important;
            font-weight: 500 !important;
        }}
        div[data-testid="stFileUploader"] section {{
            background-color: {bg_surface} !important;
            border: 1px dashed {border_strong} !important;
            border-radius: 10px !important;
        }}
        div[data-testid="stFileUploader"] section *,
        div[data-testid="stFileUploader"] small {{ color: {text_main} !important; }}
        div[data-testid="stFileUploader"] button {{
            background-color: {bg_subtle} !important;
            color: {text_main} !important;
            border: 1px solid {border_strong} !important;
        }}

        .minimal-header {{
            padding-bottom: 16px;
            margin-bottom: 18px;
            border-bottom: 1px solid {border_light};
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 14px;
        }}
        .minimal-title {{
            font-size: 1.55rem; font-weight: 700; letter-spacing: -0.025em;
            color: {text_main}; margin: 0; line-height: 1.2;
        }}
        .minimal-sub {{ font-size: 0.88rem; color: {text_sub}; margin-top: 3px; }}
        .author-chip {{
            display: flex; align-items: center; gap: 11px;
            background: {bg_surface}; border: 1px solid {border_light};
            border-radius: 999px; padding: 6px 14px 6px 6px;
        }}
        .author-chip-img {{
            width: 40px; height: 40px; border-radius: 50%; object-fit: cover;
            border: 1px solid {border_strong}; flex-shrink: 0;
        }}
        .author-chip-name {{ font-size: 0.86rem; font-weight: 600; color: {text_main}; line-height: 1.25; }}
        .author-chip-role {{ font-size: 0.76rem; color: {text_sub}; line-height: 1.25; }}

        .sidebar-author-box {{
            display: flex; align-items: center; gap: 12px;
            background: {bg_surface}; border: 1px solid {border_light}; border-radius: 12px;
            padding: 12px; margin-bottom: 14px;
            color: {text_main} !important;
        }}
        .sidebar-author-box div {{
            color: {text_main} !important;
        }}
        .sidebar-author-img {{
            width: 52px; height: 52px; border-radius: 50%; object-fit: cover;
            border: 1px solid {border_strong}; flex-shrink: 0;
        }}

        .clean-card {{
            background-color: {bg_surface};
            border: 1px solid {border_light};
            border-radius: 12px;
            padding: 18px 20px;
            margin-top: 14px;
            margin-bottom: 14px;
        }}
        .clean-label {{
            font-size: 0.82rem; font-weight: 600; color: {text_sub}; margin-bottom: 8px;
            display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 6px;
        }}
        .clean-result-text {{
            font-size: 1.07rem; line-height: 1.72; color: {text_main}; font-weight: 500;
            white-space: pre-wrap; word-break: break-word;
        }}
        .example-row {{ padding: 11px 0; border-bottom: 1px solid {border_light}; }}
        .example-row:last-child {{ border-bottom: none; padding-bottom: 2px; }}
        .example-ru {{ font-size: 1.0rem; font-weight: 600; color: {text_main}; line-height: 1.5; }}
        .example-vi {{ font-size: 0.91rem; color: {text_sub}; margin-top: 3px; line-height: 1.5; }}
        .example-tag {{
            display: inline-block; font-size: 0.75rem; font-weight: 500; color: {text_sub};
            background: {bg_subtle}; padding: 2px 8px; border-radius: 6px; margin-bottom: 4px;
        }}

        .syn-ant-item {{
            padding: 7px 0; border-bottom: 1px solid {border_light};
            font-size: 0.92rem; color: {text_main}; line-height: 1.45;
        }}
        .syn-ant-item:last-child {{ border-bottom: none; }}

        .clean-table {{ width: 100%; border-collapse: collapse; font-size: 0.91rem; margin-top: 6px; }}
        .clean-table th {{
            text-align: left; padding: 9px 12px; border-bottom: 1px solid {border_strong};
            color: {text_sub}; font-weight: 600; background-color: {bg_subtle};
        }}
        .clean-table td {{
            padding: 9px 12px; border-bottom: 1px solid {border_light}; color: {text_main};
            vertical-align: top; line-height: 1.5;
        }}

        .note-callout {{
            background-color: {bg_subtle}; border-left: 3px solid {text_main}; border-radius: 0 8px 8px 0;
            padding: 12px 16px; margin-top: 12px; font-size: 0.91rem; color: {text_main}; line-height: 1.62;
        }}

        .flashcard-minimal {{
            background-color: {bg_surface}; border: 1px solid {border_strong}; border-radius: 14px;
            padding: 36px 24px; text-align: center; margin: 12px 0;
        }}
        .flashcard-word {{ font-size: 1.72rem; font-weight: 700; color: {text_main}; letter-spacing: -0.02em; }}
        .flashcard-back {{
            margin-top: 16px; padding-top: 16px; border-top: 1px solid {border_light};
            font-size: 1.1rem; font-weight: 600; color: {text_main};
        }}

        .stat-grid {{
            display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 10px 0 14px 0;
        }}
        .stat-box {{
            background: {bg_surface}; border: 1px solid {border_light}; border-radius: 10px;
            padding: 12px 14px; text-align: center;
        }}
        .stat-num {{ font-size: 1.35rem; font-weight: 700; color: {text_main}; }}
        .stat-lbl {{ font-size: 0.78rem; color: {text_sub}; margin-top: 2px; }}

        /* ===== Chuyển động & phong cách (tham chiếu nhatanh.ai) ===== */
        :root {{
            --am-ease: cubic-bezier(.22,.8,.24,1);
            --am-spring: cubic-bezier(.34,1.56,.64,1);
        }}
        @keyframes am-pop {{
            0% {{ opacity: 0; transform: translateY(16px) scale(.94); }}
            100% {{ opacity: 1; transform: none; }}
        }}
        @keyframes am-sweep {{ to {{ background-size: 100% 38%; }} }}

        [data-testid="stAppViewContainer"] {{
            background-image: radial-gradient({dots} 1px, transparent 1px) !important;
            background-size: 28px 28px !important;
        }}

        .minimal-title, .flashcard-word, .stat-num {{
            font-family: 'Fraunces', 'Noto Serif', Georgia, serif !important;
        }}
        .minimal-title {{ letter-spacing: -0.02em; }}
        .am-hl {{
            background-image: linear-gradient({hl_band}, {hl_band});
            background-repeat: no-repeat;
            background-position: 0 88%;
            background-size: 0% 38%;
            padding: 0 0.08em;
            animation: am-sweep .9s var(--am-ease) .35s forwards;
        }}
        .stat-num {{ color: {accent_ink} !important; }}
        .clean-label, .example-tag {{
            font-family: 'JetBrains Mono', ui-monospace, Menlo, monospace !important;
            font-size: 0.72rem; font-weight: 500; letter-spacing: 0.06em; text-transform: uppercase;
        }}
        .note-callout {{ border-left-color: {accent} !important; }}

        .clean-card {{ border-radius: 14px; }}
        .flashcard-minimal {{ border-radius: 20px; }}
        .sidebar-author-box {{ border-radius: 14px; }}
        .clean-card, .flashcard-minimal, .author-chip, .note-callout {{
            animation: am-pop .55s var(--am-spring) both;
        }}
        .stat-box {{
            animation: am-pop .55s var(--am-spring) both;
            transition: transform .35s var(--am-spring), border-color .2s var(--am-ease), box-shadow .25s var(--am-ease);
        }}
        .stat-box:nth-child(2) {{ animation-delay: .06s; }}
        .stat-box:nth-child(3) {{ animation-delay: .12s; }}
        .stat-box:hover, .flashcard-minimal:hover {{
            transform: translateY(-3px);
            border-color: {accent} !important;
            box-shadow: 0 14px 28px -16px {shadow};
        }}
        .flashcard-minimal {{ transition: transform .35s var(--am-spring), border-color .2s var(--am-ease), box-shadow .25s var(--am-ease); }}

        div.stButton > button, div.stDownloadButton > button, div.stFormSubmitButton > button {{
            border-radius: 10px !important;
            transition: transform .15s var(--am-spring), background-color .15s var(--am-ease),
                        border-color .15s var(--am-ease), box-shadow .25s var(--am-ease) !important;
        }}
        div.stButton > button:hover, div.stDownloadButton > button:hover, div.stFormSubmitButton > button:hover {{
            transform: translateY(-1px);
            border-color: {accent} !important;
        }}
        div.stButton > button:active, div.stDownloadButton > button:active, div.stFormSubmitButton > button:active {{
            transform: scale(.97);
        }}
        div.stButton > button[kind="primary"]:hover, div.stFormSubmitButton > button[kind="primary"]:hover {{
            box-shadow: 0 8px 20px -10px {accent};
        }}

        textarea:focus, input[type="text"]:focus, input[type="password"]:focus {{
            border-color: {accent_ink} !important;
            box-shadow: 0 0 0 3px {accent_soft} !important;
        }}
        div[data-baseweb="textarea"]:focus-within, div[data-baseweb="input"]:focus-within,
        div[data-baseweb="select"] > div:focus-within {{
            border-color: {accent_ink} !important;
            box-shadow: 0 0 0 3px {accent_soft} !important;
        }}
        textarea, input[type="text"], input[type="password"], div[data-baseweb="select"] > div {{
            transition: border-color .2s var(--am-ease), box-shadow .25s var(--am-ease) !important;
        }}

        div[data-testid="stExpander"] {{ transition: border-color .2s var(--am-ease); }}
        div[data-testid="stExpander"]:hover {{ border-color: {accent} !important; }}

        /* ===== Bố cục: thẻ điều khiển, nhãn bước, nút chọn dạng viên thuốc ===== */
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            background: {bg_surface};
            border: 1px solid {border_light} !important;
            border-radius: 20px !important;
            padding: 6px 10px 10px 10px;
            box-shadow: 0 18px 40px -28px {shadow};
        }}
        .am-step {{
            display: flex; align-items: center; gap: 10px; margin: 14px 0 8px 0;
            font-family: 'JetBrains Mono', ui-monospace, Menlo, monospace;
            font-size: 0.72rem; font-weight: 500; letter-spacing: 0.08em; text-transform: uppercase;
            color: {text_sub};
        }}
        .am-step-no {{
            display: inline-flex; align-items: center; justify-content: center;
            min-width: 26px; height: 22px; padding: 0 6px; border-radius: 999px;
            background: {accent}; color: #061323; font-weight: 600;
        }}
        .am-step::after {{ content: ""; flex: 1; height: 1px; background: {border_light}; }}

        .st-key-dir_pills div[role="radiogroup"], .st-key-level_pills div[role="radiogroup"],
        .st-key-vocab_mode_pills div[role="radiogroup"] {{
            gap: 8px !important; flex-wrap: wrap;
        }}
        .am-pill-opt, .st-key-dir_pills label[data-testid="stRadioOption"], .st-key-level_pills label[data-testid="stRadioOption"],
        .st-key-vocab_mode_pills label[data-testid="stRadioOption"],
        .st-key-dir_pills label[data-baseweb="radio"], .st-key-level_pills label[data-baseweb="radio"],
        .st-key-vocab_mode_pills label[data-baseweb="radio"] {{
            background: {bg_subtle};
            border: 1px solid {border_light};
            border-radius: 999px;
            padding: 7px 16px !important;
            margin: 0 !important;
            cursor: pointer;
            transition: background-color .2s var(--am-ease), border-color .2s var(--am-ease), transform .3s var(--am-spring);
        }}
        .st-key-dir_pills label[data-testid="stRadioOption"] > div > div:first-child,
        .st-key-level_pills label[data-testid="stRadioOption"] > div > div:first-child,
        .st-key-vocab_mode_pills label[data-testid="stRadioOption"] > div > div:first-child,
        .st-key-dir_pills label[data-baseweb="radio"] > div:first-child,
        .st-key-level_pills label[data-baseweb="radio"] > div:first-child,
        .st-key-vocab_mode_pills label[data-baseweb="radio"] > div:first-child {{ display: none !important; }}
        .st-key-dir_pills label[data-testid="stRadioOption"]:hover, .st-key-level_pills label[data-testid="stRadioOption"]:hover,
        .st-key-vocab_mode_pills label[data-testid="stRadioOption"]:hover,
        .st-key-dir_pills label[data-baseweb="radio"]:hover, .st-key-level_pills label[data-baseweb="radio"]:hover,
        .st-key-vocab_mode_pills label[data-baseweb="radio"]:hover {{
            border-color: {accent}; transform: translateY(-1px);
        }}
        .st-key-dir_pills label:has(input:checked), .st-key-level_pills label:has(input:checked),
        .st-key-vocab_mode_pills label:has(input:checked) {{
            background: {accent} !important; border-color: {accent} !important;
        }}
        .st-key-dir_pills label:has(input:checked) p, .st-key-level_pills label:has(input:checked) p,
        .st-key-vocab_mode_pills label:has(input:checked) p {{ color: #061323 !important; font-weight: 600; }}

        /* ===== Nút chọn dạng viên thuốc dùng chung (key bắt đầu bằng pill_) ===== */
        [class*="st-key-pill_"] div[role="radiogroup"] {{ gap: 8px !important; flex-wrap: wrap; }}
        [class*="st-key-pill_"] label[data-testid="stRadioOption"], [class*="st-key-pill_"] label[data-baseweb="radio"] {{
            background: {bg_subtle}; border: 1px solid {border_light}; border-radius: 999px;
            padding: 7px 16px !important; margin: 0 !important; cursor: pointer;
            transition: background-color .2s var(--am-ease), border-color .2s var(--am-ease), transform .3s var(--am-spring);
        }}
        [class*="st-key-pill_"] label[data-testid="stRadioOption"] > div > div:first-child,
        [class*="st-key-pill_"] label[data-baseweb="radio"] > div:first-child {{ display: none !important; }}
        [class*="st-key-pill_"] label:hover {{ border-color: {accent}; transform: translateY(-1px); }}
        [class*="st-key-pill_"] label:has(input:checked) {{ background: {accent} !important; border-color: {accent} !important; }}
        [class*="st-key-pill_"] label:has(input:checked) p {{ color: #061323 !important; font-weight: 600; }}

        /* ===== Tab Từ vựng: thẻ bộ từ, hướng dẫn, thẻ học ===== */
        .deck-card {{
            background: {bg_surface}; border: 1px solid {border_light}; border-radius: 14px;
            padding: 12px 14px 10px 14px; margin: 6px 0 6px 0; min-height: 84px;
            transition: border-color .2s var(--am-ease), box-shadow .25s var(--am-ease);
        }}
        .deck-card.sel {{ border-color: {accent}; box-shadow: 0 0 0 2px {accent_soft}; }}
        .deck-name {{ font-weight: 600; font-size: 0.92rem; line-height: 1.3; color: {text_main}; }}
        .deck-meta {{ font-size: 0.78rem; color: {text_sub}; margin-top: 3px; }}
        .deck-bar {{ height: 5px; border-radius: 999px; background: {bg_subtle}; margin-top: 8px; overflow: hidden; }}
        .deck-bar span {{ display: block; height: 100%; background: {accent}; border-radius: 999px; transition: width .9s var(--am-spring); }}
        .welcome-card {{
            background: {bg_surface}; border: 1px solid {accent}; border-radius: 20px;
            padding: 18px 20px; margin: 4px 0 10px 0; animation: am-pop .55s var(--am-spring) both;
        }}
        .welcome-title {{ font-family: 'Fraunces', 'Noto Serif', Georgia, serif; font-size: 1.2rem; font-weight: 700; color: {text_main}; margin-bottom: 8px; }}
        .welcome-steps div {{ display: flex; align-items: center; gap: 10px; padding: 5px 0; color: {text_main}; font-size: 0.93rem; line-height: 1.45; }}
        .today-strip {{
            background: {bg_subtle}; border-left: 3px solid {accent}; border-radius: 0 12px 12px 0;
            padding: 12px 16px; color: {text_main}; font-size: 0.93rem;
        }}
        .deck-now {{ padding: 8px 0; color: {text_main}; font-size: 0.95rem; }}
        .fc-count {{ font-size: 0.8rem; color: {text_sub}; margin-bottom: 8px; }}
        .fc-hint {{ margin-top: 12px; font-size: 0.86rem; color: {text_sub}; }}
        .fc-vi {{ font-size: 1.15rem; font-weight: 600; color: {text_main}; }}
        .fc-sub {{ font-size: 0.88rem; color: {text_sub}; margin-top: 4px; }}
        .fc-ex {{ font-size: 0.9rem; color: {text_main}; margin-top: 8px; }}

        section[data-testid="stSidebar"] h4 {{
            font-family: 'JetBrains Mono', ui-monospace, Menlo, monospace !important;
            font-size: 0.74rem !important; font-weight: 600 !important;
            letter-spacing: 0.08em; text-transform: uppercase; color: {accent_ink} !important;
            margin-top: 6px !important;
        }}
        section[data-testid="stSidebar"] hr {{ border-color: {border_light} !important; margin: 14px 0 !important; }}

        .stat-grid {{ grid-template-columns: repeat(4, 1fr) !important; }}
        .stat-box {{ border-radius: 14px; padding: 14px 12px; }}

        .clean-result-text {{ font-family: 'Fraunces', 'Noto Serif', Georgia, serif; }}
        .am-hero-word, .am-hero-sentence {{ font-size: 1.6rem !important; font-weight: 700 !important; line-height: 1.35 !important; }}
        .st-key-top_theme_toggle, .st-key-swap_dir, .st-key-quick_swap_dir {{ width: 52px !important; margin-left: auto; }}
        .st-key-top_theme_toggle button {{ font-size: 1.25rem !important; min-height: 40px; }}
        .st-key-swap_dir button, .st-key-quick_swap_dir button {{ font-size: 1.1rem !important; }}

        div[data-testid="stTooltipContent"], div[data-testid="stTooltipContent"] * {{
            background-color: {bg_surface} !important; color: {text_main} !important;
        }}
        div[data-testid="stTooltipContent"] {{ border: 1px solid {border_strong}; border-radius: 8px; }}

        button:focus-visible, [role="tab"]:focus-visible, [role="radio"]:focus-visible,
        input[type="checkbox"]:focus-visible + div {{
            outline: 2px solid {accent_ink} !important;
            outline-offset: 2px !important;
        }}
        .am-quick-label {{ font-size: 0.82rem; color: {text_sub}; margin: 6px 0 2px 0; }}

        @media (max-width: 768px) {{
            div.stButton > button, div.stDownloadButton > button, div.stFormSubmitButton > button {{
                min-height: 46px !important;
            }}
            textarea, input[type="text"], input[type="password"] {{ font-size: 16px !important; }}
            .stat-grid {{ grid-template-columns: repeat(2, 1fr) !important; }}
            div[data-testid="stTabs"] div[data-testid="stTab"] {{ padding: 10px 16px !important; flex: 0 0 auto; }}
            div[data-testid="stRadio"] label {{ padding: 6px 0 !important; }}
        }}

        /* ===== Trắc nghiệm: hiệu ứng khi trả lời đúng / sai ===== */
        @keyframes qz-pop {{
            0% {{ opacity: 0; transform: scale(.7); }}
            60% {{ opacity: 1; transform: scale(1.06); }}
            100% {{ opacity: 1; transform: none; }}
        }}
        @keyframes qz-shake {{
            0%, 100% {{ transform: translateX(0); }}
            15% {{ transform: translateX(-9px); }}
            30% {{ transform: translateX(8px); }}
            45% {{ transform: translateX(-6px); }}
            60% {{ transform: translateX(5px); }}
            75% {{ transform: translateX(-3px); }}
        }}
        @keyframes qz-ring {{
            0% {{ transform: scale(.7); opacity: .8; }}
            100% {{ transform: scale(2.3); opacity: 0; }}
        }}
        @keyframes qz-burst {{
            0% {{ opacity: 1; transform: translate(0, 0) rotate(0deg) scale(1); }}
            100% {{ opacity: 0; transform: translate(var(--dx), var(--dy)) rotate(var(--rot)) scale(.5); }}
        }}
        @keyframes qz-glow {{
            0%, 100% {{ box-shadow: 0 0 0 0 transparent; }}
            50% {{ box-shadow: 0 0 0 7px {accent_soft}; }}
        }}
        .qz-fb {{
            position: relative; display: flex; align-items: center; gap: 14px;
            padding: 14px 16px; margin: 12px 0 8px 0; border-radius: 16px; border: 1.5px solid;
        }}
        .qz-ok {{ background: {accent_soft}; border-color: {accent}; animation: qz-pop .5s var(--am-spring) both; }}
        .qz-bad {{ background: {danger_soft}; border-color: {danger}; animation: qz-shake .55s ease-in-out both; }}
        .qz-badge {{
            position: relative; flex: 0 0 auto; width: 42px; height: 42px; border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            font-size: 1.35rem; font-weight: 800; line-height: 1;
        }}
        .qz-ok .qz-badge {{ background: {accent}; color: #061323; animation: qz-pop .6s var(--am-spring) .08s both; }}
        .qz-bad .qz-badge {{ background: {danger}; color: #fff; }}
        .qz-ring {{ position: absolute; inset: 0; border-radius: 50%; border: 2px solid {accent}; animation: qz-ring .8s ease-out .12s both; }}
        .qz-title {{ font-weight: 700; font-size: 1.05rem; color: {text_main}; }}
        .qz-sum {{ font-size: .92rem; color: {text_sub}; margin-top: 2px; }}
        .qz-confetti {{ position: absolute; left: 37px; top: 50%; width: 0; height: 0; pointer-events: none; }}
        .qz-confetti i {{
            position: absolute; width: 8px; height: 12px; border-radius: 2px; background: var(--c); opacity: 0;
            animation: qz-burst .95s cubic-bezier(.15,.7,.3,1) var(--dl) both;
        }}

        .st-key-quiz_sfx {{ position: absolute; width: 1px; height: 1px; overflow: hidden; opacity: 0; pointer-events: none; }}

        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{ animation: none !important; transition: none !important; }}
            .am-hl {{ background-size: 100% 38% !important; }}
        }}

        @media (max-width: 768px) {{
            .main .block-container {{ padding: 1rem 0.85rem 2.5rem 0.85rem !important; }}
            .minimal-title {{ font-size: 1.32rem; }}
            .clean-card {{ padding: 14px 15px; }}
        }}
        </style>
        """
    )


def render_russian_knowledge_hub() -> None:
    topic = st.radio(
        "Chọn chuyên đề",
        options=KNOWLEDGE_HUB_TOPICS,
        index=0,
        horizontal=True,
        label_visibility="collapsed",
    )
    html_content = KNOWLEDGE_HUB_CONTENT.get(topic, "")
    if html_content:
        render_html(html_content)

    if topic.startswith("0."):
        st.markdown("#### Nghe phát âm mẫu theo chữ cái & từ ví dụ")
        sample_labels = [
            f"{item['letter']} — {item['example']} (đọc: {item['sound']})"
            for item in RUSSIAN_ALPHABET_SAMPLES
        ]
        sc1, sc2 = st.columns([3.2, 1.4])
        with sc1:
            selected_lbl = st.selectbox(
                "Chọn chữ cái hoặc từ ví dụ",
                options=sample_labels,
                label_visibility="collapsed",
                key="alphabet_sample_select",
            )
        with sc2:
            if st.button("Nghe phát âm mẫu", key="btn_alphabet_tts", type="primary", use_container_width=True):
                sel_idx = sample_labels.index(selected_lbl)
                sample_item = RUSSIAN_ALPHABET_SAMPLES[sel_idx]
                ex_word = sample_item["example"].split("(")[0].replace("\u0301", "").strip()
                is_slow = bool(st.session_state.get("tts_slow_mode", False))
                ab = generate_tts_audio(ex_word, "ru", slow=is_slow)
                render_tts_audio(ab)

    _render_cases_mini_quiz()


def _render_cases_mini_quiz() -> None:
    if not RUSSIAN_CASES_DRILL_BANK:
        return
    with st.expander("Luyện nhanh phản xạ 6 cách (Mini-quiz)", expanded=False):
        if "case_drill_idx" not in st.session_state:
            st.session_state["case_drill_idx"] = random.randrange(len(RUSSIAN_CASES_DRILL_BANK))
        if "case_drill_score" not in st.session_state:
            st.session_state["case_drill_score"] = 0
        if "case_drill_total" not in st.session_state:
            st.session_state["case_drill_total"] = 0
        if "case_drill_answered" not in st.session_state:
            st.session_state["case_drill_answered"] = None

        c_tot = int(st.session_state["case_drill_total"])
        c_sc = int(st.session_state["case_drill_score"])
        acc = int(round((c_sc / c_tot) * 100)) if c_tot else 0

        top1, top2 = st.columns([3, 1.1])
        with top1:
            st.markdown(
                f'<div class="am-quick-label">Điểm luyện 6 cách: <b>{c_sc}/{c_tot}</b> ({acc}%)</div>',
                unsafe_allow_html=True,
            )
        with top2:
            if st.button("Đặt lại điểm", key="btn_case_drill_reset", use_container_width=True):
                st.session_state["case_drill_score"] = 0
                st.session_state["case_drill_total"] = 0
                st.session_state["case_drill_answered"] = None
                st.session_state["case_drill_idx"] = random.randrange(len(RUSSIAN_CASES_DRILL_BANK))
                st.rerun()

        drill = RUSSIAN_CASES_DRILL_BANK[st.session_state["case_drill_idx"] % len(RUSSIAN_CASES_DRILL_BANK)]
        render_html(
            f"""
            <div class="clean-card" style="text-align:center;padding:18px;">
                <div class="fc-sub">{esc(drill["case"])} · {esc(drill["hint"])}</div>
                <div class="flashcard-word" style="font-size:1.35rem;margin-top:6px;">{esc(drill["prompt"])}</div>
            </div>
            """
        )
        answered = st.session_state.get("case_drill_answered")
        opt_cols = st.columns(2)
        for idx, opt in enumerate(drill["options"]):
            with opt_cols[idx % 2]:
                if st.button(
                    opt,
                    key=f"case_drill_opt_{idx}",
                    use_container_width=True,
                    disabled=answered is not None,
                ):
                    st.session_state["case_drill_answered"] = opt
                    st.session_state["case_drill_total"] = c_tot + 1
                    if opt == drill["correct"]:
                        st.session_state["case_drill_score"] = c_sc + 1
                    st.rerun()

        if answered is not None:
            if answered == drill["correct"]:
                st.success(f"Chính xác! **{drill['correct']}** — {drill['explanation']}")
            else:
                st.error(f"Chưa đúng. Đáp án đúng là **{drill['correct']}** — {drill['explanation']}")
            if st.button("Câu 6 cách tiếp theo", key="btn_case_drill_next", type="primary"):
                cur_idx = st.session_state["case_drill_idx"]
                choices = [i for i in range(len(RUSSIAN_CASES_DRILL_BANK)) if i != cur_idx]
                st.session_state["case_drill_idx"] = random.choice(choices) if choices else 0
                st.session_state["case_drill_answered"] = None
                st.rerun()


def render_translation_result(res: Dict[str, Any], meta_badge: str, is_dark: bool = False) -> None:
    failures = res.get("translation_failures") or {}
    labels = {"ru": "Tiếng Nga", "vi": "Tiếng Việt", "en": "Tiếng Anh"}
    for lang, (failed, total) in failures.items():
        label = labels[lang]
        detail = f" ({failed}/{total} đoạn)" if total else ""
        st.warning(f"{label} chưa dịch xong{detail}.")
    if not res.get("translation_complete", True):
        return

    kind_labels = {"word": "Tra từ", "sentence": "Phân tích câu", "paragraph": "Dịch đoạn văn"}
    kind_text = kind_labels.get(res.get("input_kind", ""), "Bản dịch")
    eff_dir = res.get("effective_dir", "")
    header_left = f"{kind_text} · {eff_dir}" if eff_dir else kind_text
    main_trans = res.get("main_translation", "")
    pron_hint = str(res.get("pronunciation_hint", "") or "").strip()
    pron_html = (
        f'<div style="margin-top:8px;font-size:0.9rem;opacity:0.82;"><b>Cách đọc gần đúng:</b> {esc(pron_hint)}</div>'
        if pron_hint
        else ""
    )

    render_html(
        f"""
        <div class="clean-card">
            <div class="clean-label">
                <span>{esc(header_left)}</span>
                <span>{esc(meta_badge)}</span>
            </div>
            <div class="clean-result-text am-hero-{esc(res.get('input_kind', ''))}">{esc(main_trans)}</div>
            {pron_html}
        </div>
        """
    )

    morph = res.get("morphology") or {}
    is_word_input = res.get("input_kind") == "word"
    is_slow_tts = bool(st.session_state.get("tts_slow_mode", False))

    if is_word_input:
        c_act1, c_act2, c_act3, _ = st.columns([1.2, 1.35, 1.35, 3.1])
    else:
        c_act1, c_act2, _ = st.columns([1.2, 1.35, 4.45])
        c_act3 = None

    with c_act1:
        render_copy_button(main_trans, "Sao chép", "main_cp", is_dark=is_dark)
    with c_act2:
        tts_lang = "ru" if re.search(r"[а-яА-ЯёЁ]", main_trans) else "vi"
        if st.button("Nghe bản dịch", key="tts_main_btn", use_container_width=True):
            audio_b = generate_tts_audio(main_trans.replace("\u0301", ""), tts_lang, slow=is_slow_tts)
            render_tts_audio(audio_b)
    if is_word_input and c_act3 is not None:
        with c_act3:
            if st.button("+ Lưu từ này", key="btn_save_single_word", use_container_width=True):
                ru_word = str(morph.get("lemma") or "").strip() or str(res.get("ru_version") or "").strip()
                if not ru_word and re.search(r"[а-яА-ЯёЁ]", main_trans):
                    ru_word = main_trans.strip()
                vi_meaning = str(res.get("vi_version") or "").strip()
                if not vi_meaning and not re.search(r"[а-яА-ЯёЁ]", main_trans):
                    vi_meaning = main_trans.strip()
                en_meaning = str(res.get("en_version") or "").strip()
                if ru_word and vi_meaning:
                    added_cnt = add_vocab_items_to_notebook(
                        [
                            {
                                "ru_accent": ru_word,
                                "vi": vi_meaning,
                                "en": en_meaning,
                                "pronunciation_hint": pron_hint,
                            }
                        ]
                    )
                    if added_cnt is not None:
                        st.toast("Đã lưu từ này vào sổ ôn tập." if added_cnt else "Từ này đã có trong sổ ôn tập.")
                else:
                    st.warning("Chưa đủ dữ liệu tiếng Nga/tiếng Việt để lưu từ này.")
    cases_table = morph.get("cases_table") or []
    verb_conj = morph.get("verb_conjugation") or {}
    usage_note = morph.get("usage_note", "")
    synonyms = res.get("synonyms") or []
    antonyms = res.get("antonyms") or []
    # Ngữ pháp quan trọng nhất lên đầu (sắp ổn định: kết quả cũ không có `importance` giữ nguyên thứ tự)
    sent_grammar = sorted(res.get("sentence_grammar") or [], key=lambda g: -int(g.get("importance") or 0))
    examples = res.get("context_examples") or []
    slang_list = res.get("slang_explanations") or []
    vocab_table = res.get("vocabulary_table") or []
    hidden_known = int(res.get("vocab_hidden_known") or 0)

    if res.get("context_note"):
        render_html(f'<div class="note-callout">{esc(res["context_note"])}</div>')


    def _sec_grammar() -> None:
        if cases_table or verb_conj or usage_note:
            meta_parts = [p for p in (morph.get("word_type"), morph.get("lemma"), morph.get("aspect_or_gender")) if p]
            meta_line = " · ".join(meta_parts)

            if verb_conj:
                v_rows = "".join(
                    f"<tr><td style='width:34%;'><b>{esc(k)}</b></td><td>{esc(v)}</td></tr>"
                    for k, v in verb_conj.items() if v
                )
                render_html(
                    f"""
                    <div class="clean-card">
                        <div class="clean-label">
                            <span>Chia động từ theo các ngôi</span>
                            <span>{esc(meta_line)}</span>
                        </div>
                        <table class="clean-table">
                            <thead><tr><th>Ngôi / Thì</th><th>Dạng chia</th></tr></thead>
                            <tbody>{v_rows}</tbody>
                        </table>
                    </div>
                    """
                )
            elif cases_table:
                c_rows = "".join(
                    f"<tr><td><b>{esc(row.get('case',''))}</b></td><td>{esc(row.get('singular','—'))}</td><td>{esc(row.get('plural','—'))}</td></tr>"
                    for row in cases_table
                )
                render_html(
                    f"""
                    <div class="clean-card">
                        <div class="clean-label">
                            <span>Biến cách theo 6 cách tiếng Nga</span>
                            <span>{esc(meta_line)}</span>
                        </div>
                        <table class="clean-table">
                            <thead><tr><th>6 Cách (Падежи)</th><th>Số ít (Ед. ч.)</th><th>Số nhiều (Мн. ч.)</th></tr></thead>
                            <tbody>{c_rows}</tbody>
                        </table>
                    </div>
                    """
                )
            if usage_note:
                render_html(f'<div class="note-callout"><b>Cách dùng ({esc(meta_line)}):</b> {esc(usage_note)}</div>')

        if sent_grammar:
            def _grammar_row(g: Dict[str, Any]) -> str:
                stars = "★" * int(g.get("importance") or 0)
                stars_html = f' <span style="color:#35BE8E;white-space:nowrap;" title="Mức quan trọng">{stars}</span>' if stars else ""
                tip_html = f"<br/><i>Mẹo nhớ: {esc(g['tip'])}</i>" if g.get("tip") else ""
                return (
                    f"<tr><td><b>{esc(g.get('segment',''))}</b></td>"
                    f"<td>{esc(g.get('grammar_tag',''))}{stars_html}</td>"
                    f"<td>{esc(g.get('explanation',''))}{tip_html}</td></tr>"
                )

            g_rows = "".join(_grammar_row(g) for g in sent_grammar)
            has_importance = any(g.get("importance") for g in sent_grammar)
            g_label = "Ngữ pháp quan trọng (★ = mức ưu tiên với trình độ của bạn)" if has_importance else "Giải thích ngữ pháp"
            render_html(
                f"""
                <div class="clean-card">
                    <div class="clean-label"><span>{g_label}</span></div>
                    <table class="clean-table">
                        <thead><tr><th>Cụm từ / Từ</th><th>Ngữ pháp (Cách / Thể)</th><th>Giải thích</th></tr></thead>
                        <tbody>{g_rows}</tbody>
                    </table>
                </div>
                """
            )

        if slang_list:
            slang_rows = "".join(
                f"<tr><td><b>{esc(s.get('term',''))}</b></td><td>{esc(s.get('full_form',''))}</td><td>{esc(s.get('meaning_vi',''))}</td></tr>"
                for s in slang_list
            )
            render_html(
                f"""
                <div class="clean-card">
                    <div class="clean-label"><span>Tiếng lóng &amp; viết tắt</span></div>
                    <table class="clean-table">
                        <thead><tr><th>Từ lóng</th><th>Dạng đầy đủ</th><th>Giải nghĩa</th></tr></thead>
                        <tbody>{slang_rows}</tbody>
                    </table>
                </div>
                """
            )


    def _sec_examples() -> None:
        if examples:
            ex_html = "".join(
                f"""
                <div class="example-row">
                    <span class="example-tag">{esc(ex.get('context','Ví dụ'))}</span>
                    <div class="example-ru">{esc(ex.get('ru',''))}</div>
                    <div class="example-vi">{esc(ex.get('vi',''))}</div>
                </div>
                """
                for ex in examples
            )
            render_html(f'<div class="clean-card"><div class="clean-label"><span>Ví dụ áp dụng theo ngữ cảnh</span></div>{ex_html}</div>')
            ex_btn_cols = st.columns(min(3, len(examples)))
            for idx, ex in enumerate(examples[:3]):
                with ex_btn_cols[idx]:
                    if st.button(f"Nghe ví dụ {idx + 1}", key=f"tts_ex_{idx}", use_container_width=True):
                        ab = generate_tts_audio(ex["ru"].replace("\u0301", ""), "ru", slow=is_slow_tts)
                        render_tts_audio(ab)


    def _sec_vocab() -> None:
        if vocab_table:
            st.markdown('<div class="am-quick-label">Chọn các từ muốn lưu vào sổ ôn tập hoặc bấm Nghe từng từ:</div>', unsafe_allow_html=True)
            selected_vocab: List[Dict[str, Any]] = []
            for idx, r in enumerate(vocab_table):
                ru_w = str(r.get("ru_accent", "")).strip()
                vi_w = str(r.get("vi", "")).strip()
                en_w = str(r.get("en", "")).strip()
                vc1, vc2, vc3 = st.columns([0.45, 4.35, 1.0])
                with vc1:
                    checked = st.checkbox(
                        f"Chọn {ru_w}",
                        value=True,
                        key=f"vocab_sel_{idx}_{ru_w}",
                        label_visibility="collapsed",
                    )
                    if checked:
                        selected_vocab.append(r)
                with vc2:
                    en_part = f" · *{en_w}*" if en_w else ""
                    st.markdown(f"**{ru_w}** — {vi_w}{en_part}")
                    meta_bits = [str(r.get(k) or "").strip() for k in ("pos", "cefr")]
                    meta_bits.append("★" * int(r.get("importance") or 0))
                    meta_line = " · ".join(b for b in meta_bits if b)
                    reason = str(r.get("reason") or "").strip()
                    if meta_line or reason:
                        st.caption(f"{meta_line} — {reason}" if meta_line and reason else (meta_line or reason))
                    if r.get("example"):
                        ex_vi = f" — {r['example_vi']}" if r.get("example_vi") else ""
                        st.caption(f"Ví dụ: {r['example']}{ex_vi}")
                with vc3:
                    if st.button("Nghe", key=f"tts_vocab_{idx}_{ru_w}", use_container_width=True):
                        ab = generate_tts_audio(ru_w.replace("\u0301", ""), "ru", slow=is_slow_tts)
                        render_tts_audio(ab)

            sb1, sb2, _ = st.columns([1.8, 1.5, 2.7])
            with sb1:
                if st.button(
                    f"Lưu đã chọn ({len(selected_vocab)})",
                    key="btn_save_selected_vocab",
                    type="primary",
                    disabled=not selected_vocab,
                    use_container_width=True,
                ):
                    added = add_vocab_items_to_notebook(selected_vocab)
                    if added is not None:
                        st.toast(f"Đã lưu {added} từ mới vào sổ." if added else "Các từ đã chọn đều đã có trong sổ.")
            with sb2:
                if st.button(
                    f"Lưu tất cả ({len(vocab_table)})",
                    key="btn_save_vocab",
                    use_container_width=True,
                ):
                    added = add_vocab_items_to_notebook(vocab_table)
                    if added is not None:
                        st.toast(f"Đã lưu {added} từ mới vào sổ." if added else "Các từ này đã có trong sổ.")

        if hidden_known:
            st.caption(
                f"Đã ẩn {hidden_known} từ bạn đã có trong sổ ôn tập."
                + ("" if vocab_table else " Mọi từ quan trọng ở đây bạn đều đã học.")
            )

        if synonyms or antonyms:
            sa_c1, sa_c2 = st.columns(2)
            with sa_c1:
                if synonyms:
                    render_html('<div class="clean-label" style="margin-top:8px;"><span>Từ đồng nghĩa (Синонимы)</span></div>')
                    for idx, s in enumerate(synonyms):
                        sc1, sc2 = st.columns([3.6, 1.1])
                        with sc1:
                            st.markdown(f"**{s['ru']}** — {s['vi']}")
                        with sc2:
                            if st.button("Nghe", key=f"tts_syn_{idx}_{s['ru']}", use_container_width=True):
                                ab = generate_tts_audio(str(s["ru"]).replace("\u0301", ""), "ru", slow=is_slow_tts)
                                render_tts_audio(ab)
            with sa_c2:
                if antonyms:
                    render_html('<div class="clean-label" style="margin-top:8px;"><span>Từ trái nghĩa (Антонимы)</span></div>')
                    for idx, a in enumerate(antonyms):
                        ac1, ac2 = st.columns([3.6, 1.1])
                        with ac1:
                            st.markdown(f"**{a['ru']}** — {a['vi']}")
                        with ac2:
                            if st.button("Nghe", key=f"tts_ant_{idx}_{a['ru']}", use_container_width=True):
                                ab = generate_tts_audio(str(a["ru"]).replace("\u0301", ""), "ru", slow=is_slow_tts)
                                render_tts_audio(ab)


    def _sec_compare() -> None:
        e1, e2, e3 = st.columns(3)
        with e1:
            st.caption("Tiếng Nga")
            st.write(res.get("ru_version") or ("Chưa dịch xong" if "ru" in failures else "—"))
        with e2:
            st.caption("Tiếng Việt")
            st.write(res.get("vi_version") or ("Chưa dịch xong" if "vi" in failures else "—"))
        with e3:
            st.caption("Tiếng Anh")
            st.write(res.get("en_version") or ("Chưa dịch xong" if "en" in failures else "—"))
    sections: List[Tuple[str, Any]] = []
    if cases_table or verb_conj or usage_note or sent_grammar or slang_list:
        sections.append(("Ngữ pháp", _sec_grammar))
    if examples:
        sections.append(("Ví dụ", _sec_examples))
    if vocab_table or synonyms or antonyms or hidden_known:
        sections.append(("Từ vựng & liên quan", _sec_vocab))
    sections.append(("Nga · Việt · Anh", _sec_compare))
    for sec_tab, (_, sec_fn) in zip(st.tabs([t for t, _ in sections]), sections):
        with sec_tab:
            sec_fn()
