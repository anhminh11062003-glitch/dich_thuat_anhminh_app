# Anh Minh Translate

Ứng dụng Streamlit dịch thuật Nga ⇄ Việt ⇄ Anh, ngữ pháp 6 cách tiếng Nga và ôn từ vựng đồng bộ đa thiết bị.

## Chạy cục bộ
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Cấu hình (st.secrets hoặc biến môi trường)
| Khóa | Mục đích |
|---|---|
| `SUPABASE_URL`, `SUPABASE_KEY` | Đồng bộ đa thiết bị (không có thì dùng SQLite cục bộ) |
| `DATA_ENCRYPTION_KEY` | Khóa Fernet mã hóa API key người dùng |
| `SESSION_SIGNING_SECRET` | **Nên đặt** khi triển khai: khóa ký token đăng nhập |
| `AUTHOR_ADMIN_PASSWORD` | Mật khẩu trang quản trị tác giả |
| `SHARED_DEMO_GEMINI_KEY`, `DAILY_DEMO_LIMIT` | Khóa Gemini dùng thử chung và số lượt mỗi ngày (mặc định 12) |
| `FORMSPREE_ENDPOINT` | Gửi thông báo đăng ký mới |

## Kiểm thử
```bash
pip install -r requirements-dev.txt
pytest -q
```
