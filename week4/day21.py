learner1 = {
    "id": "L01",
    "name": "Ada",
    "target": 60
}

learner2 = {
    "id": "L02",
    "name": "David",
    "target": 90
}

print(learner1["name"], learner1["target"])
print(learner2["name"], learner2["target"])

for learner in [learner1, learner2]:
    print("Name:", learner["name"])
    print("Target:", learner["target"])
    print("Minutes:", learner.get("minutes", 0))


"""
4. Knowledge check
When is .get() helpful? When a field might be missing and you have a sensible default. If the field is required, using learner["name"] can help you catch an incomplete record.

Why use IDs instead of names? Two learners might have the same name, or a learner might change their name. A unique, stable ID lets you identify the right record.
Practice
Add a completed field to Ada’s record with a value of 45. Then use .get() to print completed minutes for both learners, using 0 when the field is missing.
"""
