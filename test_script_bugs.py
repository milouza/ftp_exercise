from script_bugs import compute_focus_level, select_tasks, estimate_durations


def test_compute_focus_level():
    assert compute_focus_level(9) == "High"
    assert compute_focus_level(5) == "Medium"
    assert compute_focus_level(3) == "Low"
    assert compute_focus_level(-1) == "invalid"


def test_select_tasks():
    assert select_tasks("High") == ["Deep Work", "Team Sync", "Creative Writing"]
    assert select_tasks("Medium") == ["Emails", "Documentation"]
    assert select_tasks("Low") == ["Break", "Stretching", "Meditation"]
    assert select_tasks("invalid") == []


def test_estimate_durations():
    tasks = ["Deep Work", "Emails", "Team Sync", "Creative Writing", "Unknown"]
    durations = estimate_durations(tasks)
    assert durations["Deep Work"] == 180
    assert durations["Emails"] == 45
    assert durations["Team Sync"] == 30
    assert durations["Creative Writing"] == 60
    assert durations["Unknown"] == 15
