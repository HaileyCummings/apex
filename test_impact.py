from brief import build_brief
from impact import find_impact


def test_s1_late_12_days():
    assert find_impact("S1", 12) == [
        {"name": "Prototype build", "days_late": 7, "estimated_cost": 28000}]


def test_delay_within_slack():
    assert find_impact("S1", 5) == []


def test_ranked_by_cost():
    assert [m["estimated_cost"] for m in find_impact("S1", 30)] == [100000, 90000]


def test_brief_needs_approval():
    brief = build_brief("S1", 30)
    assert brief["total_cost"] == 190000
    assert brief["needs_approval"]
