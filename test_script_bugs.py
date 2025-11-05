# test_script_bugs.py
import pytest
from script_bugs import compute_focus_level, select_tasks, estimate_durations, execute_schedule, summarize


def test_compute_focus_level():
    assert compute_focus_level(9) == "High"
    assert compute_focus_level(6) == "Medium"
    assert compute_focus_level(4) == "Low"
    assert compute_focus_level(-1) == "invalid"
    assert compute_focus_level(25) == "invalid"


def test_select_tasks():
    assert select_tasks("High") == ["Deep Work", "Team Sync", "Creative Writing"]
    assert select_tasks("Medium") == ["Emails", "Documentation"]
    assert select_tasks("Low") == ["Break", "Stretching", "Meditation"]
    assert select_tasks("invalid") == []


def test_execute_schedule():
    durations = {
        "Deep Work": 180,
        "Team Sync": 30,
        "Creative Writing": 60  #last one should be skipped
    }
    completed = execute_schedule(durations)
    assert completed == ["Deep Work", "Team Sync"]

    short_durations = {
        "Break": 15,
        "Stretching": 15,
        "Meditation": 15
    }
    completed_all = execute_schedule(short_durations)
    assert completed_all == ["Break", "Stretching", "Meditation"]