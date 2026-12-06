# Anh Minh Translate

Ứng dụng Streamlit dịch thuật Nga ⇄ Việt ⇄ Anh, ngữ pháp 6 cách tiếng Nga và ôn từ vựng đồng bộ đa thiết bị.

## Hai phần dịch

| Tab | Dùng khi | Kết quả |
|---|---|---|
| **Dịch nhanh** | Chỉ cần bản dịch | Chỉ bản dịch (kèm sao chép, nghe). Có Gemini API Key riêng thì dùng Gemini với prompt tối giản; không có hoặc lỗi thì dùng bộ dịch miễn phí. Không trừ lượt dùng thử chung. |
| **Dịch & Học** | Vừa dịch vừa học | Bản dịch + ngữ pháp quan trọng nhất với trình độ của bạn + từ vựng mới theo hồ sơ học. Từ đã có trong sổ ôn tập (kể cả đã thuộc) tự ẩn, không phân biệt dấu trọng âm. |

**Hồ sơ học** (trình độ CEFR A0–C1, lĩnh vực, mục tiêu) nằm trong mục «Hồ sơ học của bạn» ở tab Dịch & Học và được lưu vào tài khoản dưới khóa `learner_profile` của payload (không cần migration). Khách chưa đăng nhập chỉ giữ hồ sơ trong phiên.

Lịch sử dịch lưu kèm `mode` (`quick` / `study`; mục cũ không có khóa được coi là `study`). Mỗi tab chỉ hiện lịch sử của mình; giới hạn 50 mục cho Dịch & Học và 20 mục cho Dịch nhanh.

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
| `SESSION_SIGNING_SECRET` | **Nên đặt** một chuỗi ngẫu nhiên dài (vd `python -c "import secrets;print(secrets.token_hex(32))"`): khóa ký token đăng nhập. Nếu thiếu, app tự suy ra từ khóa khác hoặc dùng khóa ngẫu nhiên (mất phiên khi khởi động lại) |
| `AUTHOR_ADMIN_PASSWORD` | Mật khẩu trang quản trị tác giả |
| `SHARED_DEMO_GEMINI_KEY`, `DAILY_DEMO_LIMIT` | Khóa Gemini dùng thử chung và số lượt mỗi ngày (mặc định 12) |
| `FORMSPREE_ENDPOINT` | Gửi thông báo đăng ký mới |

## Kiểm thử
```bash
pip install -r requirements-dev.txt
pytest -q
```

## Cập nhật lưu trữ tài khoản

- SQLite tự tạo bảng biên nhận thao tác khi ứng dụng khởi động chức năng lưu tài khoản. Sao lưu `anhminh_users.db` trước khi triển khai.
- Với Supabase, sao lưu `am_users` và chạy [migration đồng bộ tài khoản](supabase/migrations/20261206000100_account_sync.sql) trên môi trường thử có cùng schema. Ứng dụng gọi RPC bằng `SUPABASE_KEY` phía máy chủ có quyền `service_role` (secret key hoặc khóa service-role cũ).
- Khi cập nhật môi trường đang dùng, dừng các tiến trình phiên bản cũ trước khi phiên bản mới nhận yêu cầu ghi. Migration giữ lại payload của từng tài khoản. Nếu phiên bản cũ từng ghi vào SQLite trong lúc mất kết nối Supabase, đối chiếu bản sao SQLite với Supabase trước khi chuyển đổi để xử lý các thay đổi chưa lên cloud. Nếu cần quay về phiên bản cũ, tạm dừng ghi cho đến khi đã kiểm tra dữ liệu phát sinh sau nâng cấp.
- Khi có cấu hình Supabase, Supabase xác nhận các lần lưu. Nếu dịch vụ tạm gián đoạn, ứng dụng báo lỗi lưu. Lượt trắc nghiệm chưa lưu có thể thử lại trong phiên đang mở. Với cài đặt SQLite độc lập, ứng dụng lưu trực tiếp vào tệp SQLite.
