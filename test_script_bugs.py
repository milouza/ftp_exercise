import pytest
from script_bugs import compute_focus_level, select_tasks, estimate_durations


def test_compute_focus_level():
    # Test various inputs for sleep hours
    assert compute_focus_level(9) == "High"
    assert compute_focus_level(6) == "Medium"
    assert compute_focus_level(3) == "Low"
    assert compute_focus_level(-1) == "invalid"
    assert compute_focus_level(25) == "invalid"


def test_select_tasks():
    # Test that the correct tasks are returned based on focus level
    high_tasks = ["Deep Work", "Team Sync", "Creative Writing"]
    low_tasks = ["Break", "Stretching", "Meditation"]
    assert select_tasks("High") == high_tasks
    assert select_tasks("Low") == low_tasks


def test_estimate_durations():
    # Test duration estimation for known tasks
    tasks = ["Deep Work", "Emails"]
    durations = estimate_durations(tasks)
    assert durations["Deep Work"] == 180
    assert durations["Emails"] == 45
    # Test a default task duration
    durations_with_default = estimate_durations(["Break"])
    assert durations_with_default["Break"] == 15
