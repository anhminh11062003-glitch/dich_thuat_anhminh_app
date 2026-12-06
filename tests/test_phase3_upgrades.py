"""Kiểm thử giai đoạn 3: dọn phụ thuộc dư, bố cục nút flashcard thân thiện di động, onboarding & cảnh báo link phiên."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_requirements_removed_unused_speech_recognition():
    req_text = (ROOT / "requirements.txt").read_text(encoding="utf-8")
    assert "speechrecognition" not in req_text.lower()
    assert "streamlit" in req_text.lower()
    assert "python-docx" in req_text.lower()
    assert "pypdf" in req_text.lower()


def test_flashcard_uses_mobile_friendly_two_column_rows():
    src = (ROOT / "vocab_ui.py").read_text(encoding="utf-8")
    assert 'p1, p2 = st.columns(2)' in src
    assert 'n1, n2 = st.columns(2)' in src
    assert 'key="fc_flip"' in src and 'key="fc_tts"' in src
    assert 'key="fc_prev"' in src and 'key="fc_next"' in src


def test_guest_onboarding_and_session_link_warning_present():
    src = (ROOT / "app.py").read_text(encoding="utf-8")
    assert 'btn_dismiss_guest_onboarding' in src
    assert 'Không chia sẻ nguyên đường link này cho người khác' in src
    assert 'Đang xem bản dịch cơ bản.' in src
