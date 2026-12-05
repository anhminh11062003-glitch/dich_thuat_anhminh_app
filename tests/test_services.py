import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from services import (  # noqa: E402
    compute_backoff_delay,
    compute_review_update,
    compute_study_streak,
    create_session_token,
    pick_quiz_target,
    verify_session_token,
    _generate_quiz_question,
)

NOW = datetime(2026, 12, 5, 9, 0)


def test_review_good_increases_interval():
    r1 = compute_review_update({}, 2, NOW)
    assert r1["level"] == 1 and r1["next_review"] == "2026-12-06"
    r2 = compute_review_update({"level": 1}, 2, NOW)
    assert r2["level"] == 2 and r2["next_review"] == "2026-12-08" and r2["mastered"]


def test_review_forgot_resets_and_counts_lapse():
    r = compute_review_update({"level": 3, "lapses": 1}, 0, NOW)
    assert r["level"] == 0 and r["lapses"] == 2 and r["next_review"] == "2026-12-05" and not r["mastered"]


def test_review_level_capped():
    r = compute_review_update({"level": 99}, 2, NOW)
    assert r["next_review"] == "2027-01-04"


def test_streak():
    log = {"2026-12-05": 3, "2026-12-04": 1, "2026-12-03": 2, "2026-12-01": 5}
    assert compute_study_streak(log, NOW) == 3
    assert compute_study_streak({"2026-12-04": 1}, NOW) == 1
    assert compute_study_streak({}, NOW) == 0


def test_backoff_grows():
    assert compute_backoff_delay(0) < compute_backoff_delay(2)


def test_session_token_roundtrip_and_tamper():
    tok = create_session_token("minh", 2)
    assert verify_session_token(tok) == ("minh", 2)
    assert verify_session_token(tok[:-1] + ("0" if tok[-1] != "0" else "1")) is None
    assert verify_session_token(create_session_token("minh", 1, ttl_days=-1)) is None


def _pool(n=6):
    return [{"ru_accent": f"w{i}", "vi": f"v{i}", "next_review": "2099-01-01"} for i in range(n)]


def test_quiz_has_four_unique_options():
    q = _generate_quiz_question(_pool(), "ru_to_vi")
    assert len(set(q["options"])) == 4 and q["correct"] in q["options"]
    assert _generate_quiz_question(_pool(3)) is None


def test_pick_quiz_target_prefers_lapsed():
    pool = _pool()
    pool[0]["lapses"] = 50
    picks = [pick_quiz_target(pool)["ru_accent"] for _ in range(300)]
    assert picks.count("w0") > 150
