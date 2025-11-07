# Activity Planner System
# Simulates daily task reporting and planning

def compute_focus_level(hours_slept):
    if hours_slept < 0 or hours_slept > 24:
        focus = "invalid"

    elif hours_slept >= 8:
        focus = "High"
        print("Focus level:", focus)

    elif hours_slept >= 5:
        focus = "Medium"
        print("Focus level:", focus)

    else:
        focus = "Low"
        print("Focus level:", focus)

    return focus


def select_tasks(focus_level):
    tasks = []
    if focus_level == "High":
        tasks.append("Deep Work")
        tasks.append("Team Sync")
        tasks.append("Creative Writing")
    elif focus_level == "Medium":
        tasks.append("Emails")
        tasks.append("Documentation")
    elif focus_level == "Low":
        tasks.append("Break")
        tasks.append("stretching")
        tasks.append("Meditation")
    else:
        print("Unknown focus level")
    return tasks


def estimate_durations(tasks):
    durations = {}
    for task in tasks:
        if task == "Deep Work":
            durations[task] = 180
        elif task in ["Emails", "Documentation"]:
            durations[task] = 45
        elif task == "Team Sync":
            durations[task] = 30
        elif task == "Creative Writing":
            durations[task] = 60
        else:
            durations['task'] = 15
    print("Estimated durations:", durations)
    return durations


def execute_schedule(durations):
    completed = []
    time_budget = 240  # 4 hours
    for task in durations:
        if durations[task] < time_budget:
            print("Executing:", task)
            time_budget -= durations[task]
            completed.append(task)
        else:
            print("Skipping:", task, "- Not enough time")
    return completed


def summarize(completed_tasks, planned_tasks):
    print("Summary:")
    print("Planned:", planned_tasks)
    print("Completed:", completed_tasks)
    missed = set(planned_tasks) - set(completed_tasks)
    if len(missed) > 0:
        print("Missed:", missed)
    else:
        print("All tasks completed!")
    return missed


def main():
    hours_slept = 6
    focus = compute_focus_level(hours_slept)

    tasks = select_tasks(focus)
    if len(tasks) == 0:
        print("No tasks selected. Exiting.")
        return

    estimated_dur = estimate_durations(tasks)
    completed = execute_schedule(estimated_dur)
    summerized = summarize(completed, tasks)
    return estimated_dur, summerized


main()
