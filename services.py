"""
Anh Minh Translate — Lớp xử lý logic, bảo mật, đồng bộ Supabase/SQLite, dịch thuật & TTS
Tác giả: Mai Văn Minh — Sinh viên năm 4, Chuyên ngành Đóng tàu, СПбГМТУ (Xanh-Petecbua)
"""

from collections import OrderedDict
from contextlib import closing
from copy import deepcopy
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
import base64
import csv
import hashlib
import hmac
import html
import io
import json
import logging
import os
import random
import re
import secrets
import sqlite3
import threading
import time
from typing import Any, Callable, Dict, List, NamedTuple, Optional, Tuple
import urllib.error
import urllib.parse
import urllib.request

import streamlit as st

logger = logging.getLogger("anhminh")

try:
    from deep_translator import GoogleTranslator
except Exception:
    GoogleTranslator = None

try:
    from gtts import gTTS
except Exception:
    gTTS = None

try:
    import docx as python_docx
except Exception:
    python_docx = None

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None

try:
    from cryptography.fernet import Fernet, InvalidToken
except Exception:
    Fernet = None
    InvalidToken = Exception

from data import (
    AUTHOR_NOTIFICATION_EMAIL,
    DIRECTION_OPTIONS,
    ENC_API_KEY_PREFIX,
    MAX_AI_CACHE_SIZE,
    MAX_HISTORY_ITEMS,
    MAX_MEM_CACHE_SIZE,
    MAX_QUICK_HISTORY_ITEMS,
    PREFERRED_GEMINI_MODELS,
    PREFERRED_GEMINI_MODELS_FAST,
    PREFERRED_GEMINI_MODELS_QUALITY,
    RUSSIAN_SLANG_DICT,
    SESSION_TOKEN_TTL_DAYS,
    SQLITE_DB_PATH,
)


def _get_secret_or_env(key: str, default: str = "") -> str:
    try:
        if key in st.secrets:
            val = str(st.secrets[key]).strip()
            if val:
                return val
    except Exception:
        pass
    return os.environ.get(key, default).strip()


DEFAULT_AUTHOR_PASSWORD = _get_secret_or_env("AUTHOR_ADMIN_PASSWORD", "")
DATA_ENCRYPTION_KEY = _get_secret_or_env("DATA_ENCRYPTION_KEY", "")
_EXPLICIT_SIGNING_SECRET = _get_secret_or_env("SESSION_SIGNING_SECRET", "")
if _EXPLICIT_SIGNING_SECRET:
    SESSION_SIGNING_SECRET = _EXPLICIT_SIGNING_SECRET
elif DEFAULT_AUTHOR_PASSWORD or DATA_ENCRYPTION_KEY:
    # Suy ra từ bí mật đã có để không làm mất phiên đăng nhập hiện tại; nên đặt SESSION_SIGNING_SECRET riêng.
    SESSION_SIGNING_SECRET = f"am_session_{DEFAULT_AUTHOR_PASSWORD or DATA_ENCRYPTION_KEY}_v12"
    logger.warning("Chưa đặt SESSION_SIGNING_SECRET: đang suy ra khóa ký từ bí mật khác. Hãy đặt khóa riêng.")
else:
    # Không có bất kỳ bí mật nào: dùng khóa ngẫu nhiên mỗi lần khởi động thay vì chuỗi cố định đoán được.
    SESSION_SIGNING_SECRET = secrets.token_hex(32)
    logger.warning("Chưa đặt SESSION_SIGNING_SECRET: dùng khóa ngẫu nhiên, phiên đăng nhập mất khi máy chủ khởi động lại.")
SUPABASE_URL = _get_secret_or_env("SUPABASE_URL", "").rstrip("/")
SUPABASE_KEY = _get_secret_or_env("SUPABASE_KEY", "")
FORMSPREE_ENDPOINT = _get_secret_or_env("FORMSPREE_ENDPOINT", "")
SHARED_DEMO_GEMINI_KEY = re.sub(r'[\s"\'\`]+', "", _get_secret_or_env("SHARED_DEMO_GEMINI_KEY", ""))
try:
    DAILY_DEMO_LIMIT = max(0, int(_get_secret_or_env("DAILY_DEMO_LIMIT", "12") or "12"))
except Exception:
    DAILY_DEMO_LIMIT = 12

SESSION_TOKEN_TTL_DAYS = 30
ENC_API_KEY_PREFIX = "enc::"


def clean_api_key(raw_key: str) -> str:
    if not raw_key:
        return ""
    return re.sub(r'[\s"\'\`]+', "", raw_key.strip())


def verify_author_password(input_pwd: str) -> bool:
    if not input_pwd or not DEFAULT_AUTHOR_PASSWORD:
        return False
    return hmac.compare_digest(input_pwd.strip(), DEFAULT_AUTHOR_PASSWORD)


def get_demo_usage_today() -> Dict[str, Any]:
    today = datetime.now().strftime("%Y-%m-%d")
    raw = st.session_state.get("demo_usage")
    if isinstance(raw, dict) and str(raw.get("date", "")) == today:
        try:
            cnt = max(0, int(raw.get("count", 0)))
        except Exception:
            cnt = 0
        normalized = {"date": today, "count": cnt}
    else:
        normalized = {"date": today, "count": 0}
        st.session_state["demo_usage"] = normalized
    return normalized


def get_remaining_demo_quota() -> int:
    if not SHARED_DEMO_GEMINI_KEY or DAILY_DEMO_LIMIT <= 0:
        return 0
    usage = get_demo_usage_today()
    return max(0, DAILY_DEMO_LIMIT - int(usage.get("count", 0)))


def consume_demo_quota() -> bool:
    today = datetime.now().strftime("%Y-%m-%d")

    def increment(payload):
        usage = payload.get("demo_usage") or {}
        count = int(usage.get("count", 0)) if usage.get("date") == today else 0
        payload["demo_usage"] = {"date": today, "count": count + 1}

    return save_learning_change(increment)


def _normalize_username(raw: str) -> str:
    return re.sub(r"[^a-z0-9_.@-]", "", raw.strip().lower())


PBKDF2_ITERATIONS = 600000
LEGACY_PBKDF2_ITERATIONS = 120000
PASSWORD_HASH_PREFIX = "pbkdf2_sha256"
MIN_PASSWORD_LENGTH = 8


def _hash_password(password: str, salt: Optional[str] = None, iterations: int = PBKDF2_ITERATIONS) -> str:
    """Băm mật khẩu PBKDF2-SHA256; định dạng mới ghi rõ số vòng lặp: pbkdf2_sha256$vòng$salt$hash."""
    salt_val = salt or secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_val.encode("utf-8"), iterations)
    return f"{PASSWORD_HASH_PREFIX}${iterations}${salt_val}${dk.hex()}"


def _parse_password_hash(stored_hash: str) -> Tuple[int, str, str]:
    parts = stored_hash.split("$")
    if len(parts) == 4 and parts[0] == PASSWORD_HASH_PREFIX:
        return int(parts[1]), parts[2], parts[3]
    if len(parts) == 2:  # định dạng cũ salt$hash (120000 vòng)
        return LEGACY_PBKDF2_ITERATIONS, parts[0], parts[1]
    raise ValueError("Định dạng băm không hợp lệ")


def _verify_password(password: str, stored_hash: str) -> bool:
    try:
        iterations, salt_val, hex_hash = _parse_password_hash(stored_hash)
        expected = _hash_password(password, salt_val, iterations).split("$")[-1]
        return hmac.compare_digest(hex_hash, expected)
    except Exception:
        return False


def password_needs_rehash(stored_hash: str) -> bool:
    """True nếu mật khẩu đang băm bằng định dạng/số vòng yếu hơn hiện tại (nâng cấp khi đăng nhập thành công)."""
    try:
        return _parse_password_hash(stored_hash)[0] < PBKDF2_ITERATIONS
    except Exception:
        return False


MAX_FAILED_ATTEMPTS = 5
LOCKOUT_SECONDS = 900


@st.cache_resource
def _throttle_store() -> Dict[str, Any]:
    return {"lock": threading.Lock(), "data": {}}


def throttle_remaining(key: str) -> int:
    """Số giây còn bị khóa của một khóa (vd 'login:minh' hoặc 'admin'); 0 nếu không bị khóa."""
    store = _throttle_store()
    with store["lock"]:
        entry = store["data"].get(key)
        if not entry:
            return 0
        return max(0, int(entry["locked_until"] - time.time()))


def throttle_register_failure(key: str) -> None:
    """Ghi nhận một lần sai; sai {MAX_FAILED_ATTEMPTS} lần liên tiếp thì khóa {LOCKOUT_SECONDS}s."""
    store = _throttle_store()
    now = time.time()
    with store["lock"]:
        data = store["data"]
        if len(data) > 5000:
            for k in [k for k, v in data.items() if v["locked_until"] < now and v["count"] < 1]:
                data.pop(k, None)
        entry = data.get(key) or {"count": 0, "locked_until": 0.0}
        if entry["locked_until"] and entry["locked_until"] < now:
            entry = {"count": 0, "locked_until": 0.0}
        entry["count"] += 1
        if entry["count"] >= MAX_FAILED_ATTEMPTS:
            entry["locked_until"] = now + LOCKOUT_SECONDS
            entry["count"] = 0
        data[key] = entry


def throttle_reset(key: str) -> None:
    store = _throttle_store()
    with store["lock"]:
        store["data"].pop(key, None)


def _get_fernet() -> Optional[Any]:
    if Fernet is None or not DATA_ENCRYPTION_KEY:
        return None
    try:
        return Fernet(DATA_ENCRYPTION_KEY.encode("utf-8"))
    except Exception:
        return None


def encrypt_api_key(raw_key: str) -> str:
    """Mã hóa Gemini API Key bằng Fernet (gắn tiền tố enc::) trước khi lưu DB."""
    if not raw_key:
        return ""
    val = str(raw_key).strip()
    if val.startswith(ENC_API_KEY_PREFIX):
        return val
    cleaned = clean_api_key(val)
    if not cleaned:
        return ""
    fernet = _get_fernet()
    if fernet is None:
        return cleaned
    try:
        token = fernet.encrypt(cleaned.encode("utf-8")).decode("utf-8")
        return f"{ENC_API_KEY_PREFIX}{token}"
    except Exception:
        return cleaned


def decrypt_api_key(stored_key: str) -> str:
    """Giải mã Gemini API Key đã mã hóa (tương thích ngược với khóa cũ dạng văn bản thuần)."""
    if not stored_key:
        return ""
    val = str(stored_key).strip()
    if not val.startswith(ENC_API_KEY_PREFIX):
        return clean_api_key(val)
    fernet = _get_fernet()
    if fernet is None:
        return ""
    try:
        decrypted = fernet.decrypt(val[len(ENC_API_KEY_PREFIX):].encode("utf-8")).decode("utf-8")
        return clean_api_key(decrypted)
    except (InvalidToken, Exception):
        return ""


def _set_supabase_error(msg: str) -> None:
    try:
        st.session_state["last_supabase_error"] = msg
    except Exception:
        pass


def _format_supabase_error(op: str, exc: Exception) -> str:
    if isinstance(exc, urllib.error.HTTPError):
        body = _http_error_body(exc)
        detail = f" — {body[:200]}" if body else ""
        return f"Supabase ({op}) HTTP {exc.code}: {exc.reason}{detail}"
    return f"Supabase ({op}) lỗi kết nối: {exc}"


def _get_browser_cookie(name: str) -> str:
    try:
        if hasattr(st, "context") and hasattr(st.context, "cookies"):
            return urllib.parse.unquote(str(st.context.cookies.get(name, "")).strip())
    except Exception:
        pass
    return ""


def create_session_token(username: str, token_version: int = 1, ttl_days: int = SESSION_TOKEN_TTL_DAYS) -> str:
    """Tạo token phiên đã ký HMAC-SHA256 kèm hạn dùng (exp) và phiên bản (tv) để giữ đăng nhập an toàn."""
    token_obj = {
        "u": username,
        "exp": int(time.time()) + int(ttl_days) * 86400,
        "tv": int(token_version),
    }
    raw_json = json.dumps(token_obj, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    p_b64 = base64.urlsafe_b64encode(raw_json).decode("ascii").rstrip("=")
    sig = hmac.new(SESSION_SIGNING_SECRET.encode("utf-8"), p_b64.encode("ascii"), hashlib.sha256).hexdigest()[:32]
    return f"{p_b64}.{sig}"


def verify_session_token(token: str) -> Optional[Tuple[str, int]]:
    """Xác thực chữ ký HMAC-SHA256 và hạn dùng (exp); trả về (username, token_version) hoặc None."""
    if not token or "." not in token:
        return None
    try:
        p_b64, sig = token.split(".", 1)
        expected = hmac.new(SESSION_SIGNING_SECRET.encode("utf-8"), p_b64.encode("ascii"), hashlib.sha256).hexdigest()[:32]
        if not hmac.compare_digest(sig, expected):
            return None
        pad = "=" * (-len(p_b64) % 4)
        data = json.loads(base64.urlsafe_b64decode((p_b64 + pad).encode("ascii")).decode("utf-8"))
        if not isinstance(data, dict):
            return None
        uname = str(data.get("u", "")).strip()
        exp = int(data.get("exp", 0))
        tv = int(data.get("tv", 1))
        if not uname or exp < int(time.time()):
            return None
        return uname, tv
    except Exception:
        return None


def _is_cloud_sync_enabled() -> bool:
    return bool(SUPABASE_URL and SUPABASE_KEY)


@st.cache_resource
def _init_sqlite_db(path) -> bool:
    try:
        with closing(sqlite3.connect(path)) as conn, conn:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS am_users (
                    username TEXT PRIMARY KEY,
                    payload TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS am_account_operations (
                    username TEXT NOT NULL,
                    operation_id TEXT NOT NULL,
                    PRIMARY KEY (username, operation_id)
                )
                """
            )
            conn.commit()
        return True
    except Exception:
        return False


def _supabase_headers() -> Dict[str, str]:
    h = {
        "apikey": SUPABASE_KEY,
        "Content-Type": "application/json",
    }
    if SUPABASE_KEY.startswith("eyJ"):
        h["Authorization"] = f"Bearer {SUPABASE_KEY}"
    return h


def _supabase_json(path: str, data: Optional[Dict[str, Any]] = None) -> Any:
    body = None if data is None else json.dumps(data, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        f"{SUPABASE_URL}/rest/v1/{path}", data=body, headers=_supabase_headers()
    )
    # Hồ sơ có thể nặng hàng trăm KB (lịch sử dịch + sổ từ): nới thời gian chờ theo kích thước dữ liệu.
    timeout = min(30.0, 10.0 + (len(body) if body else 0) / 20000)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.load(response)


def _read_cloud_account(username: str, select: str) -> Optional[Dict[str, Any]]:
    rows = _supabase_json(f"am_users?username=eq.{urllib.parse.quote(username)}&select={select}")
    if not rows:
        return None
    row = rows[0]
    if isinstance(row["payload"], str):
        row["payload"] = json.loads(row["payload"])
    return row


def db_get_user(username: str) -> Optional[Dict[str, Any]]:
    uname = _normalize_username(username)
    if not uname:
        return None
    if _is_cloud_sync_enabled():
        try:
            row = _read_cloud_account(uname, "payload")
        except Exception as exc:
            _set_supabase_error(_format_supabase_error("db_get_user", exc))
            return None
        _set_supabase_error("")
        return row["payload"] if row else None

    if _init_sqlite_db(SQLITE_DB_PATH):
        try:
            with closing(sqlite3.connect(SQLITE_DB_PATH)) as conn:
                row = conn.execute("SELECT payload FROM am_users WHERE username = ?", (uname,)).fetchone()
                return json.loads(row[0]) if row else None
        except (sqlite3.Error, ValueError):
            logger.warning("Không đọc được hồ sơ SQLite", exc_info=True)
    return None


AccountChange = Callable[[Dict[str, Any]], Optional[bool]]


def _prepare_account_change(payload: Dict[str, Any], change: AccountChange) -> bool:
    if change(payload) is False:
        return False
    if payload.get("api_key"):
        payload["api_key"] = encrypt_api_key(str(payload["api_key"]))
    payload["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return True


def _http_error_body(exc: urllib.error.HTTPError) -> str:
    if not hasattr(exc, "_cached_body"):
        try:
            exc._cached_body = exc.read().decode("utf-8", errors="ignore").strip()
        except Exception:
            exc._cached_body = ""
    return exc._cached_body


def _is_schema_missing(exc: Exception) -> bool:
    """Migration chưa chạy trên Supabase: thiếu cột sync_revision hoặc hàm am_commit_account."""
    if not isinstance(exc, urllib.error.HTTPError) or exc.code not in (400, 404):
        return False
    body = _http_error_body(exc)
    return any(k in body for k in ("sync_revision", "am_commit_account", "PGRST202", "PGRST204", "42703", "42883"))


def _mutate_cloud_account_legacy(
    uname: str, change: AccountChange, create: bool
) -> Optional[Dict[str, Any]]:
    """Lưu không cần RPC (dùng khi migration chưa áp dụng): đọc -> sửa -> upsert theo username."""
    row = _read_cloud_account(uname, "payload")
    if (row is None and not create) or (row is not None and create):
        return None
    payload = deepcopy(row["payload"]) if row else {}
    if not _prepare_account_change(payload, change):
        return None
    body = json.dumps(
        {"username": uname, "payload": payload, "updated_at": payload["updated_at"]}, ensure_ascii=False
    ).encode("utf-8")
    headers = {**_supabase_headers(), "Prefer": "resolution=merge-duplicates,return=minimal"}
    request = urllib.request.Request(
        f"{SUPABASE_URL}/rest/v1/am_users?on_conflict=username", data=body, headers=headers, method="POST"
    )
    with urllib.request.urlopen(request, timeout=min(30.0, 10.0 + len(body) / 20000)):
        pass
    return payload


def _mutate_cloud_account(
    uname: str, change: AccountChange, operation_id: str, create: bool
) -> Optional[Dict[str, Any]]:
    for attempt in range(4):
        try:
            row = _read_cloud_account(uname, "payload,sync_revision")
            if row is None and not create:
                return None
            payload = deepcopy(row["payload"]) if row else {}
            # With an existing account, still ask the RPC about a create retry.
            # It checks the operation receipt before rejecting a duplicate username.
            if not (create and row) and not _prepare_account_change(payload, change):
                # A replay may no longer satisfy the original precondition.
                # Ask for the receipt, without an expected revision that could write.
                revision = -1
            else:
                revision = row["sync_revision"] if row and not create else None
            result = _supabase_json("rpc/am_commit_account", {
                "p_username": uname,
                "p_expected_revision": revision,
                "p_operation_id": operation_id,
                "p_payload": payload,
            })
        except (OSError, ValueError) as exc:
            if _is_schema_missing(exc):
                return _mutate_cloud_account_legacy(uname, change, create)
            if isinstance(exc, urllib.error.HTTPError) and exc.code not in (408, 429, 500, 502, 503, 504):
                raise
            if attempt == 3:
                raise
            time.sleep(compute_backoff_delay(attempt, base=0.15))
            continue

        if result == "saved":
            return payload
        if result == "applied":
            return db_get_user(uname)
        if result != "conflict" or revision in (None, -1):
            return None
    _set_supabase_error("Hồ sơ đang được cập nhật ở phiên khác. Hãy thử lưu lại.")
    return None


def db_mutate_user(
    username: str, change: AccountChange, *, operation_id: Optional[str] = None, create: bool = False
) -> Optional[Dict[str, Any]]:
    """Áp dụng thay đổi trên hồ sơ mới nhất và lưu biên nhận thao tác cùng giao dịch."""
    uname = _normalize_username(username)
    if not uname:
        return None
    operation_id = operation_id or secrets.token_hex(16)

    if _is_cloud_sync_enabled():
        _set_supabase_error("")
        try:
            return _mutate_cloud_account(uname, change, operation_id, create)
        except (OSError, ValueError, KeyError) as exc:
            _set_supabase_error(_format_supabase_error("am_commit_account", exc))
            return None

    if _init_sqlite_db(SQLITE_DB_PATH):
        try:
            with closing(sqlite3.connect(SQLITE_DB_PATH)) as conn, conn:
                conn.execute("BEGIN IMMEDIATE")
                row = conn.execute("SELECT payload FROM am_users WHERE username = ?", (uname,)).fetchone()
                payload = json.loads(row[0]) if row else {}
                applied = conn.execute(
                    "SELECT 1 FROM am_account_operations WHERE username = ? AND operation_id = ?",
                    (uname, operation_id),
                ).fetchone()
                if applied and row:
                    return payload
                if (create and row) or (not create and not row):
                    return None
                if not _prepare_account_change(payload, change):
                    return None
                conn.execute(
                    "INSERT INTO am_users (username, payload, updated_at) VALUES (?, ?, ?) "
                    "ON CONFLICT(username) DO UPDATE SET payload=excluded.payload, updated_at=excluded.updated_at",
                    (uname, json.dumps(payload, ensure_ascii=False), payload["updated_at"]),
                )
                conn.execute(
                    "INSERT INTO am_account_operations (username, operation_id) VALUES (?, ?)",
                    (uname, operation_id),
                )
                return payload
        except (sqlite3.Error, ValueError):
            logger.warning("Không ghi được hồ sơ SQLite", exc_info=True)
    return None


def db_create_user(username: str, payload: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    return db_mutate_user(username, lambda current: current.update(payload), create=True)


def revoke_account_sessions(payload: Dict[str, Any]) -> None:
    payload["token_version"] = int(payload.get("token_version", 1)) + 1


def _extract_user_summary(uname: str, payload: Dict[str, Any], updated_at: str) -> Dict[str, str]:
    prof = payload.get("profile") or {}
    raw_api_key = str(payload.get("api_key", "")).strip()
    has_key = bool(raw_api_key and (raw_api_key.startswith(ENC_API_KEY_PREFIX) or clean_api_key(raw_api_key)))
    return {
        "username": uname,
        "full_name": str(prof.get("full_name", "") or "—"),
        "student_year": str(prof.get("student_year", "") or "—"),
        "university": str(prof.get("university", "") or "—"),
        "has_api_key": "Có" if has_key else "Chưa",
        "vocab_count": str(len(payload.get("vocab_notebook") or [])),
        "history_count": str(len(payload.get("translation_history") or [])),
        "login_count": str(payload.get("login_count", 1)),
        "last_login": str(payload.get("last_login_at") or updated_at)[:19],
        "created_at": str(payload.get("created_at") or updated_at)[:19],
    }


def db_list_all_users() -> List[Dict[str, str]]:
    """Dành cho Chế độ Tác giả xem thông tin tài khoản và hoạt động đăng nhập (bảo vệ mật khẩu & API Key)."""
    users: List[Dict[str, str]] = []
    if _is_cloud_sync_enabled():
        try:
            url = f"{SUPABASE_URL}/rest/v1/am_users?select=username,payload,updated_at&order=updated_at.desc&limit=200"
            req = urllib.request.Request(url, headers=_supabase_headers(), method="GET")
            with urllib.request.urlopen(req, timeout=8) as resp:
                rows = json.loads(resp.read().decode("utf-8"))
                _set_supabase_error("")
                for r in rows:
                    uname = str(r.get("username", ""))
                    if not uname:
                        continue
                    payload = r.get("payload")
                    if isinstance(payload, str):
                        payload = json.loads(payload)
                    if isinstance(payload, dict) and payload.get("password_hash"):
                        users.append(_extract_user_summary(uname, payload, str(r.get("updated_at", ""))))
                return users
        except Exception as exc:
            _set_supabase_error(_format_supabase_error("db_list_all_users", exc))
            return users

    _init_sqlite_db(SQLITE_DB_PATH)
    try:
        with closing(sqlite3.connect(SQLITE_DB_PATH)) as conn:
            rows = conn.execute("SELECT username, payload, updated_at FROM am_users ORDER BY updated_at DESC LIMIT 200").fetchall()
            for uname, raw_p, upd in rows:
                if not uname:
                    continue
                payload = json.loads(raw_p) if raw_p else {}
                if isinstance(payload, dict) and payload.get("password_hash"):
                    users.append(_extract_user_summary(str(uname), payload, str(upd)))
    except Exception:
        pass
    return users


def export_users_to_csv(users: List[Dict[str, str]]) -> bytes:
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["Username", "Ho_va_Ten", "Nam_hoc", "Truong", "So_lan_dang_nhap", "Lan_cuoi_dang_nhap", "So_tu_vung", "So_luot_dich", "Da_cai_API_Key"])
    for u in users:
        w.writerow([u["username"], u["full_name"], u["student_year"], u["university"], u["login_count"], u["last_login"], u["vocab_count"], u["history_count"], u["has_api_key"]])
    return ("\ufeff" + out.getvalue()).encode("utf-8")


def _last_error_hint() -> str:
    err = st.session_state.get("last_supabase_error", "")
    return f"\n\nChi tiết: {err}" if err else ""


def save_account_fields(**fields: Any) -> bool:
    username = st.session_state.get("auth_username")
    if username and db_mutate_user(username, lambda payload: payload.update(fields)) is None:
        st.warning("Chưa lưu được cài đặt tài khoản. Hãy thử lại.")
        return False
    return True


_LEARNING_FIELDS = (
    ("vocab_notebook", "saved_vocab_notebook", list),
    ("translation_history", "translation_history", list),
    ("study_log", "study_log", dict),
    ("demo_usage", "demo_usage", dict),
)


def save_learning_change(change: AccountChange, *, operation_id: Optional[str] = None) -> bool:
    username = st.session_state.get("auth_username")
    if username:
        payload = db_mutate_user(username, change, operation_id=operation_id)
        if payload is None:
            return False
    else:
        payload = {field: deepcopy(st.session_state.get(state, kind())) for field, state, kind in _LEARNING_FIELDS}
        if change(payload) is False:
            return False

    for field, state, kind in _LEARNING_FIELDS:
        value = payload.get(field)
        st.session_state[state] = value if isinstance(value, kind) else kind()
    return True


def history_mode(entry: Any) -> str:
    """Mục lịch sử thuộc tab nào: «quick» (Dịch nhanh) hoặc «study» (Dịch & Học; mục cũ không có khóa mode)."""
    return "quick" if isinstance(entry, dict) and entry.get("mode") == "quick" else "study"


def history_for_mode(history: List[Dict[str, Any]], mode: str) -> List[Dict[str, Any]]:
    return [h for h in history if history_mode(h) == mode]


def _trim_history(history: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Giữ giới hạn riêng cho từng mode để dịch nhanh không đẩy mất lịch sử học."""
    limits = {"study": MAX_HISTORY_ITEMS, "quick": MAX_QUICK_HISTORY_ITEMS}
    counts = {"study": 0, "quick": 0}
    kept: List[Dict[str, Any]] = []
    for item in history:
        mode = history_mode(item)
        if counts[mode] < limits[mode]:
            counts[mode] += 1
            kept.append(item)
    return kept


def save_translation_history(entry: Dict[str, Any]) -> bool:
    def append(payload):
        history = payload.get("translation_history") or []
        payload["translation_history"] = _trim_history([entry, *history])

    return save_learning_change(append)


def filter_translation_history(history: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    """Lọc lịch sử dịch theo từ khóa (không phân biệt hoa/thường và dấu trọng âm tiếng Nga)."""
    q = (query or "").strip().lower().replace("\u0301", "")
    if not q:
        return list(history)
    matched: List[Dict[str, Any]] = []
    for h in history:
        haystack = " ".join(
            [
                str(h.get("full_source", "")),
                str(h.get("preview", "")),
                str((h.get("result") or {}).get("main_translation", "")),
            ]
        ).lower().replace("\u0301", "")
        if q in haystack:
            matched.append(h)
    return matched


def delete_translation_history_entry(time_str: str, full_source: str, mode: Optional[str] = None) -> bool:
    """Xóa một mục khỏi lịch sử dịch và đồng bộ tài khoản (có `mode` thì chỉ xóa mục của tab đó)."""
    removed = False

    def remove(payload):
        nonlocal removed
        history = list(payload.get("translation_history") or [])
        for idx, item in enumerate(history):
            if mode is not None and history_mode(item) != mode:
                continue
            if str(item.get("time", "")) == str(time_str) and str(item.get("full_source", "")) == str(full_source):
                history.pop(idx)
                removed = True
                break
        if not removed:
            return False
        payload["translation_history"] = history

    return save_learning_change(remove) and removed


def apply_user_payload_to_session(username: str, payload: Dict[str, Any]) -> None:
    tv = int(payload.get("token_version", 1))
    st.session_state["auth_username"] = username
    st.session_state["auth_token_version"] = tv
    prof = payload.get("profile") or {}
    st.session_state["confirmed_user_name"] = prof.get("full_name", "")
    st.session_state["confirmed_user_year"] = prof.get("student_year", "Sinh viên Năm 4")
    st.session_state["confirmed_user_uni"] = prof.get("university", "")
    st.session_state["saved_gemini_api_key"] = decrypt_api_key(str(payload.get("api_key", "")))
    today = datetime.now().strftime("%Y-%m-%d")
    raw_demo = payload.get("demo_usage")
    if isinstance(raw_demo, dict) and str(raw_demo.get("date", "")) == today:
        try:
            demo_cnt = max(0, int(raw_demo.get("count", 0)))
        except Exception:
            demo_cnt = 0
        st.session_state["demo_usage"] = {"date": today, "count": demo_cnt}
    else:
        st.session_state["demo_usage"] = {"date": today, "count": 0}
    st.session_state["theme_mode"] = payload.get("theme_mode", "light") if payload.get("theme_mode") in ("light", "dark") else "light"
    if payload.get("is_author_admin") and DEFAULT_AUTHOR_PASSWORD:
        st.session_state["is_author_admin"] = True
        try:
            if verify_admin_token(_get_browser_cookie("am_atok")):
                if "a" in st.query_params:
                    del st.query_params["a"]
            else:
                st.query_params["a"] = create_admin_token()
        except Exception:
            pass
    st.session_state["study_log"] = payload.get("study_log") if isinstance(payload.get("study_log"), dict) else {}
    st.session_state["saved_vocab_notebook"] = payload.get("vocab_notebook") if isinstance(payload.get("vocab_notebook"), list) else []
    st.session_state["translation_history"] = payload.get("translation_history") if isinstance(payload.get("translation_history"), list) else []
    if isinstance(payload.get("learner_profile"), dict):
        profile = normalize_learner_profile(payload["learner_profile"])
        st.session_state["learner_profile"] = profile
        st.session_state["learner_level"] = learner_level_from_profile(profile)
        st.session_state["translation_domain"] = profile["domain"]
        # Ô chọn ngữ cảnh ở hai tab giữ trạng thái theo khóa nên phải đặt lại để khớp hồ sơ vừa nạp
        st.session_state["domain_select"] = profile["domain"]
        st.session_state["quick_domain_select"] = profile["domain"]
    try:
        cookie_verified = verify_session_token(_get_browser_cookie("am_rtok"))
        if cookie_verified == (username, tv):
            if "s" in st.query_params:
                del st.query_params["s"]
        else:
            st.query_params["s"] = create_session_token(username, tv)
    except Exception:
        pass


ADMIN_TOKEN_TTL_DAYS = 30


def create_admin_token(ttl_days: int = ADMIN_TOKEN_TTL_DAYS) -> str:
    """Token tác giả ký HMAC kèm hạn dùng (mặc định 30 ngày), không chứa mật khẩu."""
    exp = str(int(time.time()) + int(ttl_days) * 86400)
    sig = hmac.new(SESSION_SIGNING_SECRET.encode("utf-8"), f"author_admin_v2:{exp}".encode("ascii"), hashlib.sha256).hexdigest()[:32]
    return f"{exp}.{sig}"


def verify_admin_token(tok: str) -> bool:
    if not tok or not DEFAULT_AUTHOR_PASSWORD or "." not in tok:
        return False
    try:
        exp, sig = tok.strip().split(".", 1)
        if int(exp) < int(time.time()):
            return False
        expected = hmac.new(SESSION_SIGNING_SECRET.encode("utf-8"), f"author_admin_v2:{exp}".encode("ascii"), hashlib.sha256).hexdigest()[:32]
        return hmac.compare_digest(sig, expected)
    except Exception:
        return False


def send_user_notification_email(full_name: str, student_year: str, university: str) -> Tuple[bool, str]:
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText

    now_str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    gmail_app_pwd = _get_secret_or_env("GMAIL_APP_PASSWORD", "")
    if gmail_app_pwd:
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"[Anh Minh Translate] Sinh viên mới: {full_name} ({university})"
            msg["From"] = AUTHOR_NOTIFICATION_EMAIL
            msg["To"] = AUTHOR_NOTIFICATION_EMAIL
            html_body = (
                f"<div style='font-family:sans-serif;padding:16px;'>"
                f"<h3>Thông báo sinh viên đăng ký Anh Minh Translate</h3>"
                f"<p><b>Họ và tên:</b> {html.escape(str(full_name), quote=True)}</p>"
                f"<p><b>Năm học:</b> {html.escape(str(student_year), quote=True)}</p>"
                f"<p><b>Trường:</b> {html.escape(str(university), quote=True)}</p>"
                f"<p><b>Thời gian:</b> {now_str}</p></div>"
            )
            msg.attach(MIMEText(html_body, "html", "utf-8"))
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=8) as server:
                server.login(AUTHOR_NOTIFICATION_EMAIL, gmail_app_pwd)
                server.sendmail(AUTHOR_NOTIFICATION_EMAIL, [AUTHOR_NOTIFICATION_EMAIL], msg.as_string())
            return True, "Gmail SMTP"
        except Exception:
            pass

    headers_json = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 Chrome/126.0.0.0 Safari/537.36",
    }
    if FORMSPREE_ENDPOINT:
        try:
            req = urllib.request.Request(
                FORMSPREE_ENDPOINT,
                data=json.dumps({"Họ và tên": full_name, "Năm học": student_year, "Trường": university, "Thời gian": now_str}).encode("utf-8"),
                headers=headers_json, method="POST",
            )
            with urllib.request.urlopen(req, timeout=8) as resp:
                if resp.status in (200, 201):
                    return True, "Formspree"
        except Exception:
            pass
    return False, "DB Saved"


def resolve_effective_direction(source_text: str, selected_direction: str) -> str:
    """
    Xác định chính xác chiều dịch thực tế để KHÔNG BAO GIỜ bị lỗi nhập tiếng Việt lại ra tiếng Việt
    hay nhập tiếng Nga lại ra tiếng Nga.
    """
    if selected_direction == DIRECTION_OPTIONS[3]:  # Đối chiếu 3 ngôn ngữ
        return selected_direction

    has_cyr = bool(re.search(r"[а-яА-ЯёЁ]", source_text))
    has_latin = bool(re.search(r"[a-zA-ZăâđêôơưĂÂĐÊÔƠƯàáảãạèéẻẽẹìíỉĩịòóỏõọùúủũụỳýỷỹỵ]", source_text))

    if selected_direction == DIRECTION_OPTIONS[0]:  # Tự động (Nga ↔ Việt)
        return DIRECTION_OPTIONS[1] if has_cyr else DIRECTION_OPTIONS[2]

    if selected_direction == DIRECTION_OPTIONS[1]:  # Tiếng Nga → Tiếng Việt
        if not has_cyr and has_latin:
            return DIRECTION_OPTIONS[2]  # Người dùng gõ tiếng Việt (có dấu hoặc không dấu) -> dịch sang Nga
        return DIRECTION_OPTIONS[1]

    if selected_direction == DIRECTION_OPTIONS[2]:  # Tiếng Việt → Tiếng Nga
        if has_cyr and not has_latin:
            return DIRECTION_OPTIONS[1]  # Người dùng dán thuần tiếng Nga -> dịch sang Việt
        return DIRECTION_OPTIONS[2]

    return selected_direction


def classify_input_type(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        return "word"
    lines = [ln for ln in cleaned.splitlines() if ln.strip()]
    words = cleaned.split()
    sentence_ends = len(re.findall(r"[.!?…]+", cleaned))
    has_cyr = bool(re.search(r"[а-яА-ЯёЁ]", cleaned))
    word_limit = 3 if has_cyr else 4

    if len(lines) == 1 and len(words) <= word_limit and sentence_ends == 0:
        return "word"
    if len(lines) <= 2 and len(words) <= 25 and sentence_ends <= 1:
        return "sentence"
    return "paragraph"


def detect_slang_in_text(text: str) -> List[Dict[str, str]]:
    if not text:
        return []
    text_lower = text.lower()
    detected = []
    seen = set()
    for item in RUSSIAN_SLANG_DICT:
        w = item["word"]
        base_stem = w[:-1] if (len(w) >= 4 and w[-1] in "аяоеыи") or len(w) > 4 else w
        if re.search(rf"\b{re.escape(base_stem)}[а-яё]*\b", text_lower) and w not in seen:
            detected.append(item)
            seen.add(w)
    return detected


def chunk_text_smart(text: str, max_chars: int = 1100) -> List[str]:
    cleaned = text.strip()
    if len(cleaned) <= max_chars:
        return [cleaned] if cleaned else []

    chunks: List[str] = []
    current = ""
    for para in cleaned.split("\n"):
        para_s = para.strip()
        if not para_s:
            if current:
                current += "\n"
            continue
        if len(current) + len(para_s) + 1 <= max_chars:
            current = f"{current}\n{para_s}" if current else para_s
        else:
            if current:
                chunks.append(current.strip())
                current = ""
            if len(para_s) <= max_chars:
                current = para_s
            else:
                for sent in re.split(r"(?<=[.!?…])\s+", para_s):
                    if len(current) + len(sent) + 1 <= max_chars:
                        current = f"{current} {sent}" if current else sent
                    else:
                        if current:
                            chunks.append(current.strip())
                        if len(sent) <= max_chars:
                            current = sent
                        else:
                            for idx in range(0, len(sent), max_chars):
                                chunks.append(sent[idx : idx + max_chars])
                            current = ""
    if current.strip():
        chunks.append(current.strip())
    return chunks


@st.cache_data(ttl=3600, show_spinner=False)
def generate_tts_audio(text: str, lang_code: str, slow: bool = False) -> Optional[bytes]:
    cleaned_text = text.strip()
    if not cleaned_text or gTTS is None:
        return None
    try:
        tts = gTTS(text=cleaned_text[:650], lang=lang_code, slow=slow)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp.read()
    except Exception:
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def discover_working_gemini_models(api_key: str) -> Tuple[List[str], Optional[str]]:
    clean_k = clean_api_key(api_key)
    if not clean_k:
        return [], "Chưa có API Key."

    discovered: List[str] = []
    for api_ver in ("v1beta", "v1"):
        try:
            url = f"https://generativelanguage.googleapis.com/{api_ver}/models?key={urllib.parse.quote(clean_k)}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                for m in data.get("models", []):
                    if "generateContent" in m.get("supportedGenerationMethods", []):
                        short = m.get("name", "").replace("models/", "")
                        if "gemini" in short and "embedding" not in short and "tts" not in short and "image" not in short:
                            if short not in discovered:
                                discovered.append(short)
                if discovered:
                    break
        except urllib.error.HTTPError as http_err:
            err_body = ""
            try:
                err_body = http_err.read().decode("utf-8", errors="ignore")
            except Exception:
                pass
            if "API_KEY_INVALID" in err_body or http_err.code == 400:
                return [], "Gemini API Key không hợp lệ hoặc đã bị thu hồi."
            if "location is not supported" in err_body.lower():
                return [], "Vị trí máy chủ hiện tại không được Gemini API hỗ trợ."
        except Exception:
            pass

    if discovered:
        ordered = [p for p in PREFERRED_GEMINI_MODELS if p in discovered]
        flash_others = [d for d in discovered if "flash" in d and d not in ordered]
        rest = [d for d in discovered if d not in ordered and d not in flash_others]
        return ordered + flash_others + rest, None

    return list(PREFERRED_GEMINI_MODELS), None


def _try_multi_endpoint_translate(cleaned: str, src: str, tgt: str) -> Optional[str]:
    headers_form = {
        "Content-Type": "application/x-www-form-urlencoded;charset=utf-8",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36",
    }
    post_body = urllib.parse.urlencode({"sl": src, "tl": tgt, "q": cleaned}).encode("utf-8")

    for url in (
        "https://translate.googleapis.com/translate_a/single?client=gtx&dt=t",
        "https://translate.google.com/translate_a/single?client=at&dt=t&dj=1",
    ):
        try:
            req = urllib.request.Request(url, data=post_body, headers=headers_form, method="POST")
            with urllib.request.urlopen(req, timeout=6) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if isinstance(data, list) and data and isinstance(data[0], list):
                    chunks = [c[0] for c in data[0] if c and c[0]]
                    if chunks:
                        return "".join(chunks)
                if isinstance(data, dict) and data.get("sentences"):
                    chunks = [s.get("trans", "") for s in data["sentences"] if s.get("trans")]
                    if chunks:
                        return "".join(chunks)
        except Exception:
            pass

    if GoogleTranslator is not None:
        try:
            res = GoogleTranslator(source=src, target=tgt).translate(cleaned)
            if res and "too many requests" not in res.lower():
                return res
        except Exception:
            pass
    return None


def _get_lru_cache(name: str) -> OrderedDict:
    if name not in st.session_state or not isinstance(st.session_state[name], OrderedDict):
        st.session_state[name] = OrderedDict()
    return st.session_state[name]


class FreeTranslation(NamedTuple):
    text: str
    failed_chunks: int = 0
    total_chunks: int = 0


def _free_translations(requests: Dict[str, Tuple[str, str]]) -> Dict[str, FreeTranslation]:
    results = {}
    pending = {}
    cache = _get_lru_cache("translation_mem_cache")
    with ThreadPoolExecutor(max_workers=8) as executor:
        for target, (text, source) in requests.items():
            text = text.strip()
            if not text or source == target:
                results[target] = FreeTranslation(text)
                continue
            key = (source, target, hashlib.sha256(text.encode("utf-8")).hexdigest())
            if key in cache:
                cache.move_to_end(key)
                results[target] = FreeTranslation(cache[key])
                continue
            chunks = chunk_text_smart(text, max_chars=1100)
            pending[target] = key, [executor.submit(_try_multi_endpoint_translate, part, source, target) for part in chunks]

        for target, (key, futures) in pending.items():
            parts = [(future.result() or "").strip() for future in futures]
            failed = parts.count("")
            if failed:
                results[target] = FreeTranslation("", failed, len(parts))
                continue
            translated = "\n".join(parts)
            cache[key] = translated
            results[target] = FreeTranslation(translated)
    while len(cache) > MAX_MEM_CACHE_SIZE:
        cache.popitem(last=False)
    return results


def fast_free_translate(text: str, src: str, tgt: str) -> str:
    return _free_translations({tgt: (text, src)})[tgt].text


MAX_GEMINI_ATTEMPTS = 3
RETRYABLE_HTTP_CODES = (429, 500, 502, 503, 504)


def compute_backoff_delay(attempt: int, base: float = 0.6) -> float:
    """Thời gian chờ tăng gấp đôi sau mỗi lần thử (0.6s, 1.2s, 2.4s...) kèm nhiễu ngẫu nhiên nhỏ."""
    return base * (2 ** max(0, attempt)) + random.uniform(0, 0.2)


def call_gemini_fast_rest(
    api_key: str,
    prompt_text: str,
    temperature: float = 0.1,
    timeout_sec: int = 22,
) -> Tuple[Optional[str], Optional[str], str]:
    clean_k = clean_api_key(api_key)
    if not clean_k:
        return None, "Chưa nhập API Key.", ""

    discovered, key_err = discover_working_gemini_models(clean_k)
    if key_err:
        return None, key_err, ""

    ai_speed_mode = st.session_state.get("ai_speed_mode", "fast")
    pref_list = PREFERRED_GEMINI_MODELS_QUALITY if ai_speed_mode == "quality" else PREFERRED_GEMINI_MODELS_FAST
    ordered_discovered = [m for m in pref_list if m in discovered] + [m for m in discovered if m not in pref_list]
    pinned = st.session_state.get("pinned_gemini_model", "")
    models = ([pinned] + [m for m in ordered_discovered if m != pinned]) if (pinned and pinned in ordered_discovered) else ordered_discovered
    last_error = ""

    for model_name in models[:5]:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={urllib.parse.quote(clean_k)}"
        gen_cfg: Dict[str, Any] = {
            "temperature": temperature,
            "responseMimeType": "application/json",
        }
        if "gemini-3" in model_name:
            gen_cfg["thinkingConfig"] = {"thinkingLevel": "LOW" if ai_speed_mode == "quality" else "MINIMAL"}
        elif "2.5" in model_name:
            gen_cfg["thinkingConfig"] = {"thinkingBudget": 0}

        payload = {"contents": [{"parts": [{"text": prompt_text}]}], "generationConfig": gen_cfg}
        for attempt in range(MAX_GEMINI_ATTEMPTS):
            try:
                req = urllib.request.Request(
                    url, data=json.dumps(payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"}, method="POST",
                )
                with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                    resp_data = json.loads(resp.read().decode("utf-8"))
                    candidates = resp_data.get("candidates", [])
                    if candidates:
                        resp_parts = candidates[0].get("content", {}).get("parts", [])
                        if resp_parts and "text" in resp_parts[0]:
                            st.session_state["pinned_gemini_model"] = model_name
                            return resp_parts[0]["text"], None, model_name
                    last_error = "Gemini trả về phản hồi rỗng."
                    break
            except urllib.error.HTTPError as http_err:
                err_body = ""
                try:
                    err_body = http_err.read().decode("utf-8", errors="ignore")
                except Exception:
                    pass
                last_error = f"HTTP {http_err.code}: {err_body[:160]}"
                logger.warning("Gemini %s HTTP %s (lần %d)", model_name, http_err.code, attempt + 1)
                if "API_KEY_INVALID" in err_body:
                    return None, "Gemini API Key không chính xác.", ""
                if "location is not supported" in err_body.lower():
                    return None, "Gemini API chặn khu vực IP hiện tại.", ""
                if http_err.code == 400 and ("thinkingConfig" in err_body or "responseMimeType" in err_body):
                    payload["generationConfig"] = {"temperature": temperature}
                    continue
                if http_err.code in RETRYABLE_HTTP_CODES and attempt < MAX_GEMINI_ATTEMPTS - 1:
                    time.sleep(compute_backoff_delay(attempt))
                    continue
                break
            except (urllib.error.URLError, TimeoutError) as net_err:
                last_error = f"Lỗi mạng: {net_err}"
                logger.warning("Gemini %s lỗi mạng (lần %d): %s", model_name, attempt + 1, net_err)
                if attempt < MAX_GEMINI_ATTEMPTS - 1:
                    time.sleep(compute_backoff_delay(attempt))
                    continue
                break
            except Exception as exc:
                last_error = str(exc)
                logger.warning("Gemini %s lỗi không mong đợi: %s", model_name, exc)
                break
    return None, last_error or "Không nhận được phản hồi từ Gemini API.", ""


def _parse_json_response(raw_text: str) -> Optional[Dict]:
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip(), flags=re.IGNORECASE)
    json_match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
    if json_match:
        cleaned = json_match.group(0)
    return json.loads(cleaned)


CEFR_ORDER: Tuple[str, ...] = ("A0", "A1", "A2", "B1", "B2", "C1", "C2")
# Trường tùy chọn của từ vựng cá nhân hóa (tên trường, độ dài tối đa); mục cũ không có các trường này vẫn hợp lệ.
_VOCAB_EXTRA_FIELDS: Tuple[Tuple[str, int], ...] = (
    ("pos", 24),
    ("cefr", 3),
    ("reason", 140),
    ("example", 220),
    ("example_vi", 220),
    ("pronunciation_hint", 80),
)


def _clean_importance(value: Any) -> int:
    """Mức quan trọng 1–3 (0 = không rõ)."""
    try:
        number = int(float(str(value).strip()))
    except (TypeError, ValueError):
        return 0
    return number if number in (1, 2, 3) else 0


def validate_and_clean_ai_result(
    parsed: Dict[str, Any], input_kind: str, effective_dir: str, source_text: str = ""
) -> Dict[str, Any]:
    """Kiểm soát tuyệt đối ngôn ngữ đích & lọc dữ liệu rác."""
    if not isinstance(parsed, dict):
        return {}

    def _valid_str(v: Any) -> str:
        s = str(v or "").strip()
        if s.lower() in ("", "...", "n/a", "none", "null", "không có"):
            return ""
        return s

    main_t = _valid_str(parsed.get("main_translation"))
    ru_v = _valid_str(parsed.get("ru_version"))
    vi_v = _valid_str(parsed.get("vi_version"))
    en_v = _valid_str(parsed.get("en_version"))

    # KIỂM SOÁT TUYỆT ĐỐI CHIỀU VIỆT → NGA: main_translation PHẢI là tiếng Nga (Cyrillic)
    if effective_dir == DIRECTION_OPTIONS[2]:
        has_vi_in_main = bool(re.search(r"[ăâđêôơưàáảãạèéẻẽẹìíỉĩịòóỏõọùúủũụỳýỷỹỵ]", main_t.lower()))
        if not re.search(r"[а-яА-ЯёЁ]", main_t) or has_vi_in_main:
            if re.search(r"[а-яА-ЯёЁ]", ru_v):
                main_t = ru_v
            elif source_text.strip():
                main_t = fast_free_translate(source_text, "vi", "ru")
                ru_v = main_t
        if not re.search(r"[а-яА-ЯёЁ]", ru_v):
            ru_v = main_t
        if not vi_v:
            vi_v = source_text.strip()

    # KIỂM SOÁT TUYỆT ĐỐI CHIỀU NGA → VIỆT: main_translation PHẢI là tiếng Việt
    elif effective_dir == DIRECTION_OPTIONS[1]:
        if re.search(r"[а-яА-ЯёЁ]", main_t):
            if vi_v and not re.search(r"[а-яА-ЯёЁ]", vi_v):
                main_t = vi_v
            elif source_text.strip():
                main_t = fast_free_translate(source_text, "ru", "vi")
                vi_v = main_t

    out: Dict[str, Any] = {
        "input_kind": input_kind,
        "effective_dir": effective_dir,
        "main_translation": main_t,
        "pronunciation_hint": _valid_str(parsed.get("pronunciation_hint")),
        "ru_version": ru_v,
        "vi_version": vi_v,
        "en_version": en_v,
        "context_note": _valid_str(parsed.get("context_note")),
        "morphology": {},
        "synonyms": [],
        "antonyms": [],
        "sentence_grammar": [],
        "context_examples": [],
        "slang_explanations": [],
        "vocabulary_table": [],
    }

    if input_kind == "word" and isinstance(parsed.get("morphology"), dict):
        m = parsed["morphology"]
        clean_m: Dict[str, Any] = {
            "word_type": _valid_str(m.get("word_type")),
            "lemma": _valid_str(m.get("lemma")),
            "aspect_or_gender": _valid_str(m.get("aspect_or_gender")),
            "usage_note": _valid_str(m.get("usage_note")),
        }

        raw_cases = m.get("cases_table")
        if isinstance(raw_cases, list) and len(raw_cases) == 6:
            valid_cases = []
            for r in raw_cases:
                if isinstance(r, dict) and _valid_str(r.get("case")):
                    sg = str(r.get("singular") or "—").strip() or "—"
                    pl = str(r.get("plural") or "—").strip() or "—"
                    if sg != "—" or pl != "—":
                        valid_cases.append({"case": _valid_str(r.get("case")), "singular": sg, "plural": pl})
            if len(valid_cases) == 6:
                clean_m["cases_table"] = valid_cases

        raw_conj = m.get("verb_conjugation")
        if isinstance(raw_conj, dict):
            valid_conj = {str(k).strip(): _valid_str(v) for k, v in raw_conj.items() if _valid_str(v) and _valid_str(v) != "—"}
            if len(valid_conj) >= 4:
                clean_m["verb_conjugation"] = valid_conj

        if clean_m.get("cases_table") or clean_m.get("verb_conjugation") or clean_m.get("usage_note"):
            out["morphology"] = clean_m

    for field_name in ("synonyms", "antonyms"):
        raw_list = parsed.get(field_name)
        if isinstance(raw_list, list):
            out[field_name] = [
                {"ru": _valid_str(it.get("ru")), "vi": _valid_str(it.get("vi"))}
                for it in raw_list
                if isinstance(it, dict) and _valid_str(it.get("ru")) and _valid_str(it.get("vi"))
            ][:5]

    if input_kind in ("sentence", "paragraph") and isinstance(parsed.get("sentence_grammar"), list):
        grammar_items: List[Dict[str, Any]] = []
        for g in parsed["sentence_grammar"]:
            if not (isinstance(g, dict) and _valid_str(g.get("segment")) and _valid_str(g.get("explanation"))):
                continue
            item: Dict[str, Any] = {
                "segment": _valid_str(g.get("segment")),
                "grammar_tag": _valid_str(g.get("grammar_tag")),
                "explanation": _valid_str(g.get("explanation")),
            }
            tip = _valid_str(g.get("tip"))[:160]
            if tip:
                item["tip"] = tip
            importance = _clean_importance(g.get("importance"))
            if importance:
                item["importance"] = importance
            grammar_items.append(item)
        out["sentence_grammar"] = grammar_items[:8]

    if isinstance(parsed.get("context_examples"), list):
        out["context_examples"] = [
            {
                "context": _valid_str(ex.get("context")) or "Ví dụ áp dụng",
                "ru": _valid_str(ex.get("ru")),
                "vi": _valid_str(ex.get("vi")),
            }
            for ex in parsed["context_examples"]
            if isinstance(ex, dict) and _valid_str(ex.get("ru")) and _valid_str(ex.get("vi"))
        ][:4]

    if isinstance(parsed.get("slang_explanations"), list):
        out["slang_explanations"] = [
            {
                "term": _valid_str(s.get("term")),
                "full_form": _valid_str(s.get("full_form")),
                "meaning_vi": _valid_str(s.get("meaning_vi")),
            }
            for s in parsed["slang_explanations"]
            if isinstance(s, dict) and _valid_str(s.get("term")) and _valid_str(s.get("meaning_vi"))
        ]

    if isinstance(parsed.get("vocabulary_table"), list):
        vocab_items: List[Dict[str, Any]] = []
        for v in parsed["vocabulary_table"]:
            if not (isinstance(v, dict) and _valid_str(v.get("ru_accent")) and _valid_str(v.get("vi"))):
                continue
            item = {
                "ru_accent": _valid_str(v.get("ru_accent")),
                "vi": _valid_str(v.get("vi")),
                "en": _valid_str(v.get("en")),
            }
            for extra_key, max_len in _VOCAB_EXTRA_FIELDS:
                extra_val = _valid_str(v.get(extra_key))[:max_len]
                if extra_val:
                    item[extra_key] = extra_val
            cefr = str(item.pop("cefr", "")).strip().upper()
            if cefr in CEFR_ORDER:
                item["cefr"] = cefr
            importance = _clean_importance(v.get("importance"))
            if importance:
                item["importance"] = importance
            vocab_items.append(item)
        out["vocabulary_table"] = vocab_items[:10]

    return out


TRANSLATION_DOMAIN_OPTIONS: Dict[str, str] = {
    "general": "Đời sống",
    "academic": "Học thuật",
    "maritime": "Kỹ thuật / Đóng tàu",
}

_DOMAIN_PROMPT_RULES: Dict[str, str] = {
    "general": "NGỮ CẢNH DỊCH: Đời sống & giao tiếp hằng ngày. Ưu tiên cách diễn đạt tự nhiên, gần gũi với sinh viên tại Nga.",
    "academic": "NGỮ CẢNH DỊCH: Học thuật & giáo trình đại học. Ưu tiên thuật ngữ chuẩn xác, văn phong trang trọng.",
    "maritime": (
        "NGỮ CẢNH DỊCH: Kỹ thuật & Đóng tàu (СПбГМТУ). Ưu tiên thuật ngữ cơ khí, thủy động lực, thân tàu và máy tàu "
        "(ví dụ: ко́рпус = thân tàu, винт = chân vịt, оса́дка = mớn nước, па́луба = boong tàu)."
    ),
}


LEARNER_LEVELS: Tuple[str, ...] = ("A0", "A1", "A2", "B1", "B2", "C1")
MAX_LEARNER_GOAL_CHARS = 80
DEFAULT_LEARNER_PROFILE: Dict[str, str] = {"level": "A1", "domain": "general", "goal": ""}


def normalize_learner_profile(raw: Any) -> Dict[str, str]:
    """Chuẩn hóa hồ sơ học: trình độ CEFR, lĩnh vực mặc định và mục tiêu (≤ 80 ký tự). Dữ liệu sai/thiếu → mặc định."""
    data = raw if isinstance(raw, dict) else {}
    level = str(data.get("level") or "").strip().upper()
    domain = str(data.get("domain") or "").strip()
    goal = re.sub(r"\s+", " ", str(data.get("goal") or "")).strip()[:MAX_LEARNER_GOAL_CHARS]
    return {
        "level": level if level in LEARNER_LEVELS else DEFAULT_LEARNER_PROFILE["level"],
        "domain": domain if domain in TRANSLATION_DOMAIN_OPTIONS else DEFAULT_LEARNER_PROFILE["domain"],
        "goal": goal,
    }


def learner_level_from_profile(profile: Optional[Dict[str, Any]]) -> str:
    """A0–A1 → «beginner», các mức còn lại → «advanced» (giữ tương thích tham số `learner_level` cũ)."""
    return "beginner" if normalize_learner_profile(profile)["level"] in ("A0", "A1") else "advanced"


def get_learner_profile() -> Dict[str, str]:
    return normalize_learner_profile(st.session_state.get("learner_profile"))


def save_learner_profile(profile: Dict[str, Any]) -> bool:
    """Lưu hồ sơ học vào tài khoản (khách chưa đăng nhập: chỉ giữ trong phiên) và đồng bộ trạng thái phiên."""
    clean = normalize_learner_profile(profile)
    if not save_account_fields(learner_profile=clean):
        return False
    st.session_state["learner_profile"] = clean
    st.session_state["learner_level"] = learner_level_from_profile(clean)
    st.session_state["translation_domain"] = clean["domain"]
    return True


def _learner_profile_block(profile: Dict[str, str]) -> str:
    """Khối prompt cá nhân hóa ngữ pháp & từ vựng cho Dịch & Học."""
    lines = [
        "HỒ SƠ NGƯỜI HỌC (các quy tắc dưới đây ƯU TIÊN hơn quy tắc số lượng ở trên cho `sentence_grammar` và `vocabulary_table`):",
        f"- Trình độ tiếng Nga: {profile['level']} (CEFR).",
        f"- Lĩnh vực quan tâm: {TRANSLATION_DOMAIN_OPTIONS[profile['domain']]}.",
    ]
    if profile["goal"]:
        lines.append(f"- Mục tiêu học: {profile['goal']}.")
    lines += [
        "- `sentence_grammar` (câu/đoạn): chỉ chọn 3–5 điểm ngữ pháp QUAN TRỌNG NHẤT với đúng trình độ này (bỏ điểm quá dễ hoặc quá khó); "
        "mỗi mục thêm `importance` (1 = nên biết, 2 = quan trọng, 3 = rất quan trọng) và `tip` (mẹo nhớ ≤ 15 từ).",
        "- `vocabulary_table`: liệt kê 8–10 từ/cụm ĐÁNG HỌC NHẤT với người này (ưu tiên từ nội dung, thuật ngữ của lĩnh vực, "
        "mức CEFR cao hơn trình độ hiện tại một bậc; bỏ giới từ/liên từ/đại từ cơ bản). Với đầu vào là TỪ ĐƠN: liệt kê 3–5 từ cùng họ hoặc hay đi kèm.",
        "- Mỗi từ có: `ru_accent` (dạng nguyên mẫu, có trọng âm \\u0301), `vi`, `en`, `pos` (từ loại viết tắt), `cefr` (A1–C1), "
        "`importance` (1–3), `reason` (≤ 12 từ tiếng Việt: vì sao quan trọng với người này), `example` (1 câu tiếng Nga ngắn chứa từ đó), "
        "`example_vi`" + (", `pronunciation_hint` (cách đọc gần đúng bằng âm tiếng Việt)." if profile["level"] in ("A0", "A1") else "."),
    ]
    return "\n".join(lines)


def _vocab_variants(word: Any) -> set:
    """Các khóa so khớp của một từ (bỏ dấu trọng âm/ё; tách cặp thể «чита́ть — прочита́ть» hay «a / b»)."""
    full = normalize_russian_answer(str(word or ""))
    keys = {full} if full else set()
    for part in re.split(r"\s*(?:—|–|/|,|;)\s*", full):
        if part.strip():
            keys.add(part.strip())
    return keys


def known_vocab_keys(notebook: Optional[List[Dict[str, Any]]]) -> set:
    keys: set = set()
    for item in notebook or []:
        if isinstance(item, dict):
            keys |= _vocab_variants(item.get("ru_accent"))
    return keys


def _cefr_distance(cefr: Any, level: str) -> int:
    """Khoảng cách tới mức «một bậc trên trình độ hiện tại» (từ mới nên hơi khó hơn mức đang có)."""
    cefr_key = str(cefr or "").strip().upper()
    if cefr_key not in CEFR_ORDER:
        return len(CEFR_ORDER)
    target = min(CEFR_ORDER.index(level) + 1, len(CEFR_ORDER) - 1) if level in CEFR_ORDER else 2
    return abs(CEFR_ORDER.index(cefr_key) - target)


def personalize_vocabulary(
    vocab: Optional[List[Dict[str, Any]]],
    notebook: Optional[List[Dict[str, Any]]],
    profile: Optional[Dict[str, Any]] = None,
    limit: int = 8,
) -> Tuple[List[Dict[str, Any]], int]:
    """Chỉ giữ từ MỚI với người dùng: loại từ đã có trong sổ (kể cả đã thuộc), xếp theo mức quan trọng rồi mức CEFR phù hợp.

    Trả về (danh sách từ mới, số từ đã ẩn vì đã có trong sổ). Không sửa đè đầu vào.
    """
    known = known_vocab_keys(notebook)
    level = normalize_learner_profile(profile)["level"]
    fresh: List[Dict[str, Any]] = []
    seen: set = set()
    hidden = 0
    for item in vocab or []:
        if not isinstance(item, dict):
            continue
        variants = _vocab_variants(item.get("ru_accent"))
        if not variants or variants <= seen:
            continue
        seen |= variants
        if variants & known:
            hidden += 1
            continue
        fresh.append(deepcopy(item))
    fresh.sort(key=lambda it: (-int(it.get("importance") or 0), _cefr_distance(it.get("cefr"), level)))
    return fresh[: max(0, limit)], hidden


def _compose_three_language_text(vi_text: str, ru_text: str, en_text: str) -> str:
    return f"Tiếng Việt:\n{vi_text}\n\nTiếng Nga:\n{ru_text}\n\nTiếng Anh:\n{en_text}"


QUICK_TIMEOUT_SHORT_SEC = 15
QUICK_TIMEOUT_LONG_SEC = 25


def call_gemini_quick_translate(
    api_key: str,
    source_text: str,
    effective_dir: str,
    domain_context: str = "general",
) -> Tuple[Optional[Dict], Optional[str], float, str]:
    """Dịch nhanh: prompt tối giản, chỉ trả bản dịch (không ngữ pháp/từ vựng). Cùng kiểu trả về với call_gemini_smart_translate."""
    t0 = time.perf_counter()
    input_kind = classify_input_type(source_text)
    domain_key = domain_context if domain_context in _DOMAIN_PROMPT_RULES else "general"

    cache = _get_lru_cache("gemini_quick_cache")
    cache_key = hashlib.sha256(
        f"quick::{effective_dir}::{domain_key}::{source_text.strip()}".encode("utf-8")
    ).hexdigest()
    if cache_key in cache:
        cache.move_to_end(cache_key)
        return deepcopy(cache[cache_key]), None, 0.01, "Cache"

    three_way = effective_dir == DIRECTION_OPTIONS[3]
    if three_way:
        dir_rule = "Dịch đối chiếu NGA · VIỆT · ANH: điền đủ ba bản (bản trùng với ngôn ngữ gốc giữ nguyên nội dung gốc)."
        json_shape = '{"ru_version": "", "vi_version": "", "en_version": ""}'
    elif effective_dir == DIRECTION_OPTIONS[2]:
        dir_rule = "Dịch từ TIẾNG VIỆT sang TIẾNG NGA. `main_translation` CHỈ chứa tiếng Nga (chữ Cyrillic)."
        json_shape = '{"main_translation": ""}'
    else:
        dir_rule = "Dịch từ TIẾNG NGA sang TIẾNG VIỆT. `main_translation` CHỈ chứa tiếng Việt tự nhiên, chuẩn xác."
        json_shape = '{"main_translation": ""}'

    prompt = (
        "Bạn là dịch giả Nga – Việt – Anh chuyên nghiệp. CHỈ DỊCH: không giải thích, không phân tích ngữ pháp, không ghi chú.\n"
        f"{dir_rule}\n"
        f"{_DOMAIN_PROMPT_RULES[domain_key]}\n"
        "Giữ nguyên bố cục xuống dòng, số liệu, tên riêng và ký hiệu.\n"
        f"CHỈ TRẢ VỀ đúng 1 JSON hợp lệ: {json_shape}\n\n"
        f"Văn bản cần dịch:\n{source_text.strip()}"
    )
    timeout = QUICK_TIMEOUT_SHORT_SEC if len(source_text) <= 1500 else QUICK_TIMEOUT_LONG_SEC
    raw_text, err, model_used = call_gemini_fast_rest(
        api_key=api_key, prompt_text=prompt, temperature=0.1, timeout_sec=timeout
    )
    elapsed = time.perf_counter() - t0
    if not raw_text:
        return None, err, elapsed, ""

    try:
        parsed = _parse_json_response(raw_text) or {}
        if three_way and isinstance(parsed, dict):
            versions = [str(parsed.get(k) or "").strip() for k in ("vi_version", "ru_version", "en_version")]
            if all(versions):
                parsed["main_translation"] = _compose_three_language_text(*versions)
        cleaned = validate_and_clean_ai_result(parsed, input_kind, effective_dir=effective_dir, source_text=source_text)
        if three_way and not all(cleaned.get(f) for f in ("ru_version", "vi_version", "en_version")):
            return None, "Gemini chưa trả đủ bản dịch để đối chiếu ba ngôn ngữ.", elapsed, model_used
        if not cleaned.get("main_translation"):
            return None, "Gemini trả về JSON không có bản dịch.", elapsed, model_used
        cleaned["mode"] = "quick"
        cache[cache_key] = cleaned
        while len(cache) > MAX_AI_CACHE_SIZE:
            cache.popitem(last=False)
        return deepcopy(cleaned), None, elapsed, model_used
    except Exception as exc:
        return None, f"Lỗi đọc JSON từ Gemini: {exc}", elapsed, model_used


def call_gemini_smart_translate(
    api_key: str,
    source_text: str,
    effective_dir: str,
    learner_level: str = "beginner",
    domain_context: str = "general",
    learner_profile: Optional[Dict[str, Any]] = None,
) -> Tuple[Optional[Dict], Optional[str], float, str]:
    t0 = time.perf_counter()
    input_kind = classify_input_type(source_text)
    profile = normalize_learner_profile(learner_profile) if learner_profile is not None else None
    level_key = learner_level_from_profile(profile) if profile else ("beginner" if learner_level != "advanced" else "advanced")
    domain_key = domain_context if domain_context in _DOMAIN_PROMPT_RULES else "general"

    ai_cache = _get_lru_cache("gemini_result_cache")
    profile_part = f"::{profile['level']}::{profile['domain']}::{profile['goal']}" if profile else ""
    cache_key = hashlib.sha256(
        f"{effective_dir}::{input_kind}::{level_key}::{domain_key}{profile_part}::{source_text.strip()}".encode("utf-8")
    ).hexdigest()
    if cache_key in ai_cache:
        ai_cache.move_to_end(cache_key)
        return deepcopy(ai_cache[cache_key]), None, 0.01, "Cache"

    if effective_dir == DIRECTION_OPTIONS[2]:
        dir_rule = (
            "CHIỀU DỊCH BẮT BUỘC: TIẾNG VIỆT → TIẾNG NGA.\n"
            "- `main_translation` BẮT BUỘC CHỈ CHỨA TIẾNG NGA (chữ Cyrillic, có dấu trọng âm \\u0301 nếu là từ đơn). TUYỆT ĐỐI KHÔNG viết tiếng Việt vào `main_translation`!\n"
            "- `ru_version` là tiếng Nga; `vi_version` là tiếng Việt gốc; `en_version` là tiếng Anh."
        )
    elif effective_dir == DIRECTION_OPTIONS[1]:
        dir_rule = (
            "CHIỀU DỊCH BẮT BUỘC: TIẾNG NGA → TIẾNG VIỆT.\n"
            "- `main_translation` BẮT BUỘC CHỈ CHỨA TIẾNG VIỆT chuẩn xác, tự nhiên.\n"
            "- `ru_version` là tiếng Nga gốc; `vi_version` là tiếng Việt; `en_version` là tiếng Anh."
        )
    else:
        dir_rule = "CHIỀU DỊCH: ĐỐI CHIẾU 3 NGÔN NGỮ (NGA · VIỆT · ANH). Điền đầy đủ `ru_version`, `vi_version`, `en_version`."

    if input_kind == "word":
        task_instruction = """
Đầu vào là TỪ ĐƠN hoặc CỤM TỪ NGẮN (luôn phân tích hình thái của TỪ TIẾNG NGA tương ứng!):
1. Xác định đúng từ loại tiếng Nga (Danh từ / Tính từ / Đại từ / Động từ / Trạng từ).
2. Nếu là ĐỘNG TỪ: BẮT BUỘC điền đủ `verb_conjugation` (я, ты, он / она / оно, мы, вы, они, Quá khứ, Mệnh lệnh) và ghi rõ cặp thể НСВ / СВ vào `aspect_or_gender`. Đặt `cases_table` = [].
3. Nếu là DANH TỪ / TÍNH TỪ / ĐẠI TỪ / CỤM DANH TỪ: BẮT BUỘC điền ĐỦ 6 CÁCH vào `cases_table` (1. Именительный -> 6. Предложный, có dấu trọng âm \\u0301, cả `singular` và `plural`; nếu không có số nhiều ghi "—"). Đặt `verb_conjugation` = {}.
4. Nếu là TRẠNG TỪ / TỪ KHÔNG BIẾN CÁCH: đặt `cases_table` = [], `verb_conjugation` = {}, giải thích cách dùng & cấp so sánh vào `usage_note`.
5. BẮT BUỘC điền `synonyms` (2–4 từ đồng nghĩa tiếng Nga có trọng âm \\u0301 + nghĩa Việt) và `antonyms` (1–3 từ trái nghĩa tiếng Nga có trọng âm \\u0301 + nghĩa Việt nếu có).
6. BẮT BUỘC tạo 3 ví dụ áp dụng thực tế (`context_examples`) chứa CHÍNH từ tiếng Nga này, có dấu trọng âm \\u0301 và dịch tiếng Việt.
7. Đặt `sentence_grammar` = [].
"""
    elif input_kind == "sentence":
        task_instruction = """
Đầu vào là MỘT CÂU HOÀN CHỈNH:
1. Đặt `morphology` = {}.
2. BẮT BUỘC điền `sentence_grammar` (3–6 mục) phân tích ngữ pháp tiếng Nga (cách mấy, tại sao, thể động từ НСВ/СВ).
3. BẮT BUỘC tạo 2–3 ví dụ áp dụng (`context_examples`) dùng lại cấu trúc hoặc từ khóa chính của câu.
4. Điền `synonyms` / `antonyms` (1–3 cặp) cho từ khóa quan trọng nhất trong câu nếu phù hợp.
5. Điền `vocabulary_table` 3–6 từ khóa quan trọng (có dấu trọng âm \\u0301).
"""
    else:
        task_instruction = """
Đầu vào là ĐOẠN VĂN DÀI:
1. Dịch toàn bộ đoạn văn chuẩn xác, giữ đúng bố cục xuống dòng.
2. Đặt `morphology` = {}.
3. Điền `sentence_grammar` 3–5 điểm ngữ pháp nổi bật trong đoạn.
4. Điền `vocabulary_table` 5–8 thuật ngữ trọng tâm (có dấu trọng âm \\u0301).
5. BẮT BUỘC tạo 2 ví dụ áp dụng (`context_examples`) cho thuật ngữ/cấu trúc hay nhất trong đoạn.
"""

    if level_key == "beginner":
        level_instruction = (
            "CHẾ ĐỘ NGƯỜI MỚI BẮT ĐẦU (A0–A1):\n"
            "- Nếu đầu vào là từ đơn hoặc cụm từ ngắn, BẮT BUỘC điền `pronunciation_hint` là cách đọc gần đúng bằng âm tiếng Việt "
            "(tuân thủ quy tắc giảm âm `о → а` khi không có trọng âm và vô thanh hóa phụ âm cuối, ví dụ `хорошо́` → `kha-ra-shô`). "
            "Nếu là câu dài/đoạn văn có thể để chuỗi rỗng.\n"
            "- Giải thích ngữ pháp (`usage_note`, `sentence_grammar`, `context_note`) thật ngắn gọn, dễ hiểu cho người mới, "
            "chỉ rõ đuôi từ nào biến đổi; lấy ví dụ (`context_examples`) gắn với đời sống sinh viên (ký túc xá, siêu thị, lớp dự bị)."
        )
    else:
        level_instruction = (
            "CHẾ ĐỘ CHUYÊN SÂU:\n"
            "- Để `pronunciation_hint` = \"\" (hoặc chỉ ghi nếu là từ đơn khó đọc).\n"
            "- Phân tích ngữ pháp, sắc thái học thuật và biến cách/chia động từ đầy đủ, chuẩn xác."
        )

    domain_instruction = _DOMAIN_PROMPT_RULES[domain_key]

    if profile:
        profile_instruction = _learner_profile_block(profile)
        grammar_json = '[{"segment": "", "grammar_tag": "", "explanation": "", "importance": 2, "tip": ""}]'
        vocab_json = (
            '[{"ru_accent": "", "vi": "", "en": "", "pos": "", "cefr": "", "importance": 2, "reason": "", '
            '"example": "", "example_vi": "", "pronunciation_hint": ""}]'
        )
    else:
        profile_instruction = ""
        grammar_json = '[{"segment": "", "grammar_tag": "", "explanation": ""}]'
        vocab_json = '[{"ru_accent": "", "vi": "", "en": ""}]'

    system_prompt = f"""
Bạn là giáo sư ngôn ngữ học Nga – Việt chuyên sâu dịch thuật và thuật ngữ đại học.
{dir_rule}
{domain_instruction}
{level_instruction}
{task_instruction}
{profile_instruction}
CHỈ TRẢ VỀ đúng 1 JSON hợp lệ:
{{
  "main_translation": "",
  "pronunciation_hint": "",
  "ru_version": "",
  "vi_version": "",
  "en_version": "",
  "morphology": {{
    "word_type": "",
    "lemma": "",
    "aspect_or_gender": "",
    "cases_table": [{{"case": "1. Именительный (Cách 1)", "singular": "", "plural": ""}}],
    "verb_conjugation": {{"я": "", "ты": "", "он / она / оно": "", "мы": "", "вы": "", "они": "", "Quá khứ": "", "Mệnh lệnh": ""}},
    "usage_note": ""
  }},
  "synonyms": [{{"ru": "Từ đồng nghĩa tiếng Nga có trọng âm \\u0301", "vi": "Nghĩa tiếng Việt"}}],
  "antonyms": [{{"ru": "Từ trái nghĩa tiếng Nga có trọng âm \\u0301", "vi": "Nghĩa tiếng Việt"}}],
  "sentence_grammar": {grammar_json},
  "context_examples": [{{"context": "Ngữ cảnh ngắn", "ru": "Câu tiếng Nga có dấu trọng âm \\u0301", "vi": "Nghĩa tiếng Việt"}}],
  "slang_explanations": [{{"term": "", "full_form": "", "meaning_vi": ""}}],
  "vocabulary_table": {vocab_json},
  "context_note": "1-2 câu lưu ý ngữ pháp/ngữ cảnh ngắn gọn."
}}
"""
    raw_text, err, model_used = call_gemini_fast_rest(
        api_key=api_key,
        prompt_text=f"{system_prompt}\n\nVăn bản cần xử lý:\n{source_text.strip()}",
        temperature=0.1,
        timeout_sec=22,
    )
    elapsed = time.perf_counter() - t0
    if not raw_text:
        return None, err, elapsed, ""

    try:
        parsed = _parse_json_response(raw_text)
        cleaned = validate_and_clean_ai_result(parsed or {}, input_kind, effective_dir=effective_dir, source_text=source_text)
        if effective_dir == DIRECTION_OPTIONS[3] and not all(
            cleaned.get(field) for field in ("ru_version", "vi_version", "en_version")
        ):
            return None, "Gemini chưa trả đủ bản dịch để đối chiếu ba ngôn ngữ.", elapsed, model_used
        if not cleaned.get("main_translation"):
            return None, "Gemini trả về JSON không có bản dịch.", elapsed, model_used
        if effective_dir != DIRECTION_OPTIONS[3] and not cleaned.get("en_version"):
            cleaned["translation_failures"] = {"en": (0, 0)}
        # Kết quả chưa đầy đủ KHÔNG được cache: nếu không, «Thử dịch lại» sẽ nhận lại đúng bản thiếu thay vì gọi Gemini lần nữa.
        if not cleaned.get("translation_failures"):
            ai_cache[cache_key] = cleaned
            while len(ai_cache) > MAX_AI_CACHE_SIZE:
                ai_cache.popitem(last=False)
        return deepcopy(cleaned), None, elapsed, model_used
    except Exception as exc:
        return None, f"Lỗi đọc JSON từ Gemini: {exc}", elapsed, model_used


MAX_UPLOAD_EXTRACT_CHARS = 8000


def extract_text_from_uploaded_doc(uploaded_file) -> Tuple[Optional[str], Optional[str]]:
    name = uploaded_file.name.lower()
    raw_bytes = uploaded_file.getvalue()
    if name.endswith((".txt", ".md")):
        for enc in ("utf-8-sig", "utf-8", "cp1251", "latin-1"):
            try:
                return raw_bytes.decode(enc).strip(), None
            except Exception:
                continue
        return None, "Không thể đọc mã hóa của tệp văn bản này."

    if name.endswith(".docx"):
        if python_docx is None:
            return None, "Thiếu thư viện python-docx trong requirements.txt."
        try:
            doc = python_docx.Document(io.BytesIO(raw_bytes))
            return "\n".join(p.text.strip() for p in doc.paragraphs if p.text.strip()), None
        except Exception as exc:
            return None, f"Lỗi đọc tệp .docx: {exc}"

    if name.endswith(".pdf"):
        if PdfReader is None:
            return None, "Thiếu thư viện pypdf trong requirements.txt."
        try:
            reader = PdfReader(io.BytesIO(raw_bytes))
            pages = [page.extract_text() or "" for page in reader.pages[:15]]
            text = "\n\n".join(p.strip() for p in pages if p.strip())
            return (text, None) if text else (None, "Tệp PDF này không có lớp văn bản để trích xuất.")
        except Exception as exc:
            return None, f"Lỗi đọc tệp .pdf: {exc}"
    return None, "Định dạng tệp chưa được hỗ trợ."


def fallback_fast_translate(source_text: str, effective_dir: str, fast: bool = False) -> Dict[str, Any]:
    """Dịch bằng bộ dịch miễn phí. `fast=True` (tab Dịch nhanh) bỏ lượt dịch tiếng Anh phụ ở hai chiều Nga ⇄ Việt."""
    input_kind = classify_input_type(source_text)
    text_for_trans = source_text.strip()
    detected_slang = detect_slang_in_text(text_for_trans)
    expanded_ru = text_for_trans

    slang_inflections = {
        "препод": "преподаватель", "курсач": "курсовую работу", "лабу": "лабораторную работу",
        "лаба": "лабораторная работа", "лабы": "лабораторные работы",
        "хвосты": "академические задолженности", "хвост": "академическую задолженность",
        "общаге": "общежитии", "общага": "общежитие", "стипуха": "стипендия",
        "зачетку": "зачётную книжку", "зачетка": "зачётная книжка",
        "инфу": "информацию", "инфа": "информация", "презу": "презентацию",
        "преза": "презентация", "студак": "студенческий билет", "столовку": "столовую",
    }
    for s_form, full_rep in slang_inflections.items():
        expanded_ru = re.sub(rf"\b{re.escape(s_form)}\b", full_rep, expanded_ru, flags=re.IGNORECASE)

    if effective_dir == DIRECTION_OPTIONS[1]:
        requests = {"vi": (expanded_ru, "ru")}
        if not fast:
            requests["en"] = (expanded_ru, "ru")
        translations = _free_translations(requests)
        translations["ru"] = FreeTranslation(source_text)
        required = ("vi",)
    elif effective_dir == DIRECTION_OPTIONS[2]:
        requests = {"ru": (text_for_trans, "vi")}
        if not fast:
            requests["en"] = (text_for_trans, "vi")
        translations = _free_translations(requests)
        translations["vi"] = FreeTranslation(source_text)
        required = ("ru",)
    else:
        has_cyr = bool(re.search(r"[а-яА-ЯёЁ]", text_for_trans))
        source = "ru" if has_cyr else "auto"
        requests = {"vi": (expanded_ru, source), "en": (expanded_ru, source)}
        if not has_cyr:
            requests["ru"] = (text_for_trans, "auto")
        translations = _free_translations(requests)
        if has_cyr:
            translations["ru"] = FreeTranslation(source_text)
        required = ("vi", "ru", "en")

    vi_ver, ru_ver, en_ver = (translations.get(lang, FreeTranslation("")).text for lang in ("vi", "ru", "en"))
    complete = all(translations[lang].text for lang in required)
    main_trans = ""
    if complete:
        main_trans = translations[required[0]].text
        if len(required) == 3:
            main_trans = _compose_three_language_text(vi_ver, ru_ver, en_ver)

    vocab_list = [
        {"ru_accent": f"{s['accent']} ({s['full']})", "en": s["en"], "vi": s["vi"]}
        for s in detected_slang
    ]
    slang_explanations = [
        {"term": s["word"], "full_form": s["full"], "meaning_vi": f"{s['vi']} — VD: «{s['example']}»"}
        for s in detected_slang
    ]
    examples = [
        {"context": "Tiếng lóng đại học", "ru": s["example"], "vi": s["vi"]}
        for s in detected_slang[:2]
    ]

    return {
        "input_kind": input_kind,
        "effective_dir": effective_dir,
        "main_translation": main_trans,
        "translation_complete": complete,
        "translation_failures": {
            lang: (result.failed_chunks, result.total_chunks)
            for lang, result in translations.items() if result.failed_chunks
        },
        "ru_version": ru_ver,
        "vi_version": vi_ver,
        "en_version": en_ver,
        "morphology": {},
        "synonyms": [],
        "antonyms": [],
        "sentence_grammar": [],
        "context_examples": examples,
        "slang_explanations": slang_explanations,
        "vocabulary_table": vocab_list,
        "context_note": "Nhập Gemini API Key (miễn phí) ở thanh bên trái để bật chia 6 cách, chia động từ, từ đồng nghĩa/trái nghĩa, phân tích ngữ pháp câu dài và ví dụ áp dụng.",
    }


def is_vocab_due_today(item: Dict[str, Any], today_str: Optional[str] = None) -> bool:
    today = today_str or datetime.now().strftime("%Y-%m-%d")
    next_rev = str(item.get("next_review", "") or "").strip()
    if next_rev:
        return next_rev <= today
    return not bool(item.get("mastered", False))


REVIEW_INTERVAL_DAYS = (1, 3, 7, 14, 30)


def compute_review_update(item: Dict[str, Any], rating: int, now_dt: Optional[datetime] = None) -> Dict[str, Any]:
    """Tính trạng thái ôn mới (hàm thuần, không đụng session).
    rating: 0=Chưa nhớ (ôn lại hôm nay), 1=Nhớ mang máng (giữ mức, +1 ngày), 2=Thuộc kỹ (lên mức, giãn khoảng ôn).
    Trường cũ thiếu (ease, reviews, lapses) được gán mặc định nên dữ liệu người dùng cũ vẫn dùng được."""
    now_dt = now_dt or datetime.now()
    today = now_dt.strftime("%Y-%m-%d")
    level = max(0, int(item.get("level", 0) or 0))
    reviews = int(item.get("reviews", 0) or 0) + 1
    lapses = int(item.get("lapses", 0) or 0)
    if rating <= 0:
        level, lapses, mastered, next_review = 0, lapses + 1, False, today
    elif rating == 1:
        mastered = False
        next_review = (now_dt + timedelta(days=1)).strftime("%Y-%m-%d")
    else:
        level = min(level + 1, len(REVIEW_INTERVAL_DAYS))
        mastered = level >= 2
        next_review = (now_dt + timedelta(days=REVIEW_INTERVAL_DAYS[level - 1])).strftime("%Y-%m-%d")
    return {"level": level, "reviews": reviews, "lapses": lapses, "mastered": mastered, "next_review": next_review}


def _increase_study_activity(payload: Dict[str, Any], count: int, day: str) -> None:
    log = payload.get("study_log")
    if not isinstance(log, dict):
        log = {}
    log[day] = int(log.get(day, 0) or 0) + count
    payload["study_log"] = dict(sorted(log.items())[-60:])


def record_study_activity(operation_id: str, day: str) -> bool:
    return save_learning_change(
        lambda payload: _increase_study_activity(payload, 1, day), operation_id=operation_id
    )


def compute_study_streak(log: Dict[str, Any], today: Optional[datetime] = None) -> int:
    """Số ngày liên tiếp có ôn bài, tính đến hôm nay (hoặc hôm qua nếu hôm nay chưa ôn)."""
    day = (today or datetime.now()).date()
    if not log.get(day.strftime("%Y-%m-%d")):
        day -= timedelta(days=1)
    streak = 0
    while log.get(day.strftime("%Y-%m-%d")):
        streak += 1
        day -= timedelta(days=1)
    return streak


def _vocab_key(word: str) -> str:
    return word.strip().lower()


def _find_vocab_item(items: List[Dict[str, Any]], word: str) -> Optional[Dict[str, Any]]:
    key = _vocab_key(word)
    return next((item for item in items if _vocab_key(item.get("ru_accent") or "") == key), None)


def _review_vocab_card(card: Dict[str, Any], rating: int, *, allow_add: bool) -> bool:
    word = card.get("ru_accent")
    if not word:
        return False
    now = datetime.now()
    day = now.strftime("%Y-%m-%d")
    missing = False

    def review(payload):
        nonlocal missing
        items = payload.get("vocab_notebook") or []
        item = _find_vocab_item(items, word)
        missing = item is None and not allow_add
        if missing:
            return
        if item is None:
            item = _new_notebook_item(card, day)
            items.insert(0, item)
        item.update(compute_review_update(item, rating, now))
        if rating <= 0:
            items.remove(item)
            items.append(item)
        payload["vocab_notebook"] = items
        _increase_study_activity(payload, 1, day)

    if not save_learning_change(review):
        st.warning("Chưa lưu được lượt ôn. Hãy thử lại.")
        return False
    if missing:
        st.warning("Thẻ đã bị xóa ở phiên khác. Sổ từ đã được cập nhật.")
        return False
    return True


def preview_review_days(item: Dict[str, Any], rating: int) -> int:
    """Số ngày đến lần ôn kế tiếp nếu chấm thẻ này với mức rating (0 = ôn lại hôm nay)."""
    now_dt = datetime.now()
    upd = compute_review_update(item if isinstance(item, dict) else {}, rating, now_dt)
    next_day = datetime.strptime(upd["next_review"], "%Y-%m-%d").date()
    return max(0, (next_day - now_dt.date()).days)


def deck_progress(deck_items: List[Dict[str, Any]], saved_list: List[Dict[str, Any]]) -> Tuple[int, int]:
    """(số từ đã thuộc, tổng từ) của một bộ, tính theo sổ cá nhân (đã thuộc = mastered hoặc level >= 2)."""
    learned_keys = {
        v.get("ru_accent") for v in saved_list
        if v.get("ru_accent") and (v.get("mastered") or int(v.get("level", 0) or 0) >= 2)
    }
    done = sum(1 for it in deck_items if it.get("ru_accent") in learned_keys)
    return done, len(deck_items)


def rate_vocab_card(card: Dict[str, Any], rating: int) -> bool:
    saved = st.session_state.get("saved_vocab_notebook") or []
    allow_add = _find_vocab_item(saved, card.get("ru_accent") or "") is None
    return _review_vocab_card(card, rating, allow_add=allow_add)


def apply_quiz_srs_result(
    card: Dict[str, Any], is_correct: bool, *, operation_id: Optional[str] = None
) -> Optional[bool]:
    """Cập nhật lịch ôn SRS khi làm trắc nghiệm cho từ đã có trong sổ.
    Trả về True nếu đã cập nhật, False nếu từ chưa có trong sổ hoặc chưa đến hạn (khi trả lời đúng), None nếu lưu lỗi."""
    word = str((card or {}).get("ru_accent", "")).strip()
    if not word:
        return False
    now = datetime.now()
    day = now.strftime("%Y-%m-%d")
    changed = False

    def update(payload):
        nonlocal changed
        items = payload.get("vocab_notebook") or []
        item = _find_vocab_item(items, word)
        if item is None:
            return False
        if is_correct:
            if not is_vocab_due_today(item, day):
                return False
            item.update(compute_review_update(item, 2, now))
        else:
            item.update(compute_review_update(item, 0, now))
            items.remove(item)
            items.append(item)
        payload["vocab_notebook"] = items
        changed = True

    saved = save_learning_change(update, operation_id=operation_id)
    if not changed:
        return False
    return True if saved else None


def update_notebook_item(word: str, mastered: Optional[bool] = None) -> bool:
    """Xóa thẻ hoặc đặt trạng thái đã thuộc theo từ, kể cả khi thứ tự sổ đã thay đổi."""
    now = datetime.now()

    def change(payload):
        items = payload.get("vocab_notebook") or []
        item = _find_vocab_item(items, word)
        if item is None:
            return
        if mastered is None:
            items.remove(item)
        else:
            item["mastered"] = mastered
            item["level"] = 2 if mastered else 0
            days = REVIEW_INTERVAL_DAYS[1] if mastered else 0
            item["next_review"] = (now + timedelta(days=days)).strftime("%Y-%m-%d")
        payload["vocab_notebook"] = items

    if save_learning_change(change):
        return True
    st.warning("Chưa lưu được thay đổi trong sổ từ. Hãy thử lại.")
    return False


def remove_notebook_items(words: List[str]) -> Optional[int]:
    """Xóa nhiều từ khỏi sổ trong một lần lưu; trả về số từ đã xóa (None nếu lưu lỗi)."""
    keys = {_vocab_key(w) for w in words if w}
    removed = 0

    def change(payload):
        nonlocal removed
        items = payload.get("vocab_notebook") or []
        kept = [v for v in items if _vocab_key(str(v.get("ru_accent", ""))) not in keys]
        removed = len(items) - len(kept)
        payload["vocab_notebook"] = kept

    if not keys:
        return 0
    if save_learning_change(change):
        return removed
    st.warning("Chưa lưu được thay đổi trong sổ từ. Hãy thử lại." + _last_error_hint())
    return None


def search_vocab_items(items: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    """Tìm theo tiếng Nga (bỏ dấu trọng âm), tiếng Việt, tiếng Anh hoặc phiên âm; query rỗng trả về toàn bộ."""
    q = (query or "").strip().lower().replace("\u0301", "")
    if not q:
        return list(items)
    out = []
    for x in items:
        hay = " ".join(
            str(x.get(k, "")) for k in ("ru_accent", "vi", "en", "pronunciation", "tag")
        ).lower().replace("\u0301", "")
        if q in hay:
            out.append(x)
    return out


def _new_notebook_item(item: Dict[str, Any], day: str) -> Dict[str, Any]:
    pron = str(item.get("pronunciation") or item.get("pronunciation_hint") or "").strip()
    return {
        "ru_accent": str(item.get("ru_accent", "")).strip(),
        "en": str(item.get("en", "")).strip(),
        "vi": str(item.get("vi", "")).strip(),
        "pronunciation": pron,
        "pronunciation_hint": pron,
        "example": str(item.get("example", "")).strip(),
        "example_vi": str(item.get("example_vi", "")).strip(),
        "cefr": str(item.get("cefr", "")).strip(),
        "tag": str(item.get("tag", "")).strip()[:60],
        "level": 0,
        "next_review": day,
        "mastered": False,
    }


_BULK_SPLIT = re.compile(r"\t|\s*\|\s*|\s*;\s*|\s+[—–-]\s+|\s*[—–]\s*|\s*=\s*")
_BULK_BULLET = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+")


def parse_bulk_vocab_text(text: str, tag: str = "") -> List[Dict[str, Any]]:
    """Đọc danh sách từ dán hàng loạt: mỗi dòng «Nga — Việt [— Anh]».

    Hỗ trợ dấu phân cách: tab, |, ;, =, gạch ngang (— – hoặc « - » có khoảng trắng); bỏ qua đầu dòng
    đánh số/gạch đầu dòng, dòng tiêu đề và dòng kẻ bảng markdown.
    """
    items: List[Dict[str, Any]] = []
    for raw in (text or "").splitlines():
        line = _BULK_BULLET.sub("", raw.strip()).strip("|").strip()
        if not line or set(line) <= set("-|: \t"):
            continue
        parts = [p.strip().strip("*`") for p in _BULK_SPLIT.split(line) if p.strip()]
        if len(parts) < 2 or not re.search("[\u0400-\u04FF]", parts[0]):
            continue
        items.append({"ru_accent": parts[0], "vi": parts[1], "en": parts[2] if len(parts) > 2 else "", "tag": tag})
    return items


def add_vocab_items_to_notebook(items: List[Dict[str, Any]]) -> Optional[int]:
    day = datetime.now().strftime("%Y-%m-%d")
    added = 0

    def add(payload):
        nonlocal added
        notebook = payload.get("vocab_notebook") or []
        existing = {_vocab_key(v["ru_accent"]) for v in notebook if v.get("ru_accent")}
        new_items = []
        for item in items:
            key = _vocab_key(str(item.get("ru_accent", "")))
            if key and key not in existing:
                new_items.append(_new_notebook_item(item, day))
                existing.add(key)
        added = len(new_items)
        payload["vocab_notebook"] = [*reversed(new_items), *notebook]

    if save_learning_change(add):
        return added
    st.warning("Chưa lưu được từ vào sổ. Hãy thử lại.")
    return None


def export_vocab_to_anki_csv(vocab_list: List[Dict[str, str]]) -> bytes:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Tieng_Nga", "Phien_am", "Tieng_Viet", "Tieng_Anh"])
    for item in vocab_list:
        pron = item.get("pronunciation") or item.get("pronunciation_hint") or ""
        writer.writerow([item.get("ru_accent", ""), pron, item.get("vi", ""), item.get("en", "")])
    return ("\ufeff" + output.getvalue()).encode("utf-8")


def pick_quiz_target(pool: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Chọn từ ra đề, ưu tiên từ đến hạn ôn và từ hay sai (lapses) thay vì ngẫu nhiên đều."""
    today = datetime.now().strftime("%Y-%m-%d")
    weights = [1 + (3 if is_vocab_due_today(x, today) else 0) + 2 * int(x.get("lapses", 0) or 0) for x in pool]
    return random.choices(pool, weights=weights, k=1)[0]


def normalize_russian_answer(text: str) -> str:
    """Chuẩn hóa câu trả lời tiếng Nga: bỏ dấu trọng âm, đổi ё → е, bỏ ghi chú trong ngoặc."""
    cleaned = str(text or "").strip().lower()
    cleaned = re.sub(r"\([^)]*\)", "", cleaned)
    cleaned = cleaned.replace("\u0301", "").replace("ё", "е")
    cleaned = re.sub(r'[.,!?;:«»"\']+', "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def evaluate_russian_typing(user_input: str, expected_ru: str) -> Tuple[bool, str]:
    """Chấm bài gõ tiếng Nga linh hoạt (bỏ trọng âm, chấp nhận е thay ё, chấp nhận 1 vế nếu là cặp thể НСВ — СВ)."""
    typed_norm = normalize_russian_answer(user_input)
    if not typed_norm:
        return False, "Bạn chưa nhập từ tiếng Nga."
    candidates = [normalize_russian_answer(expected_ru)]
    for sep in (" — ", " - ", "/"):
        if sep in expected_ru:
            candidates.extend(normalize_russian_answer(part) for part in expected_ru.split(sep))
    valid = [c for c in candidates if c]
    if typed_norm in valid:
        return True, ""
    target = valid[0] if valid else ""
    # Chỉ vị trí ký tự đầu tiên khác nhau để người học sửa nhanh chính tả
    diff_idx = 0
    while diff_idx < len(typed_norm) and diff_idx < len(target) and typed_norm[diff_idx] == target[diff_idx]:
        diff_idx += 1
    if diff_idx > 0:
        return False, f"Đúng {diff_idx}/{len(target)} ký tự đầu («{target[:diff_idx]}…»), kiểm tra lại phần đuôi."
    return False, f"Gợi ý chữ cái đầu: «{target[:2]}…» ({len(target)} ký tự)."


def _generate_quiz_question(pool: List[Dict[str, Any]], quiz_dir: str = "ru_to_vi") -> Optional[Dict[str, Any]]:
    valid_pool = [x for x in pool if str(x.get("ru_accent", "")).strip() and str(x.get("vi", "")).strip()]
    if len(valid_pool) < 4:
        return None
    target = pick_quiz_target(valid_pool)
    others = [x for x in valid_pool if x["ru_accent"] != target["ru_accent"]]
    if len(others) < 3:
        return None
    distractors = random.sample(others, 3)

    if quiz_dir == "vi_to_ru_type":
        return {
            "mode": "vi_to_ru_type",
            "prompt": target["vi"],
            "correct": target["ru_accent"],
            "sub_hint": "Gõ từ tiếng Nga tương ứng (không cần dấu trọng âm, chấp nhận е thay ё):",
            "options": [],
            "answered": None,
            "target_item": dict(target),
        }

    if quiz_dir == "vi_to_ru":
        options = [target["ru_accent"]] + [d["ru_accent"] for d in distractors]
        random.shuffle(options)
        return {
            "mode": "vi_to_ru",
            "prompt": target["vi"],
            "correct": target["ru_accent"],
            "sub_hint": "Chọn từ tiếng Nga tương ứng:",
            "options": options,
            "answered": None,
            "target_item": dict(target),
        }

    if quiz_dir == "audio_to_vi":
        options = [target["vi"]] + [d["vi"] for d in distractors]
        random.shuffle(options)
        ru_plain = target["ru_accent"].split("(")[0].replace("\u0301", "").strip()
        pron = str(target.get("pronunciation") or target.get("pronunciation_hint") or "").strip()
        return {
            "mode": "audio_to_vi",
            "prompt": "",
            "audio_text": ru_plain,
            "reveal_ru": target["ru_accent"],
            "reveal_pron": pron,
            "correct": target["vi"],
            "sub_hint": "Bấm nghe phát âm tiếng Nga và chọn nghĩa tiếng Việt đúng:",
            "options": options,
            "answered": None,
            "target_item": dict(target),
        }

    options = [target["vi"]] + [d["vi"] for d in distractors]
    random.shuffle(options)
    return {
        "mode": "ru_to_vi",
        "prompt": target["ru_accent"],
        "correct": target["vi"],
        "sub_hint": "Chọn nghĩa tiếng Việt đúng:",
        "options": options,
        "answered": None,
        "target_item": dict(target),
    }