def total_minutes(sessions):
    return sum(sessions)


def progress_report(learners):
    for name, sessions in learners.items():
        total = total_minutes(sessions)
        print(f"{name}: {total} minutes")


learners = {
    "Ada": [20, 30],
    "Ben": [],
    "Chika": [45, 60, 15]
}

progress_report(learners)
