from script_bugs import compute_focus_level, select_tasks, execute_schedule


def test_compute_focus_level_high():

    hours_slept = 8
    expected_focus = "High"
    actual_focus = compute_focus_level(hours_slept)
    assert actual_focus == expected_focus


def test_compute_focus_level_low():

    hours_slept = 3
    expected_focus = "Low"
    actual_focus = compute_focus_level(hours_slept)
    assert actual_focus == expected_focus


def test_select_tasks_medium():

    focus_level = "Medium"
    expected_tasks = ["Emails", "Documentation"]
    actual_tasks = select_tasks(focus_level)
    assert actual_tasks == expected_tasks


def test_execute_schedule_logic():
    test_durations = {"Short Task": 20, "Long Task": 300}
    expected_completed = ["Short Task"]
    actual_completed = execute_schedule(test_durations)
    assert actual_completed == expected_completed
