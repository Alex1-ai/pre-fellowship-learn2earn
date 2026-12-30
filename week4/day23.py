def calculate_total(minutes_list):
    return sum(minutes_list)


def reached_target(total, target):
    return total >= target


minutes = [30, 45, 60, 25]

total = calculate_total(minutes)
target = 120

print("Total study minutes:", total)
print("Target reached:", reached_target(total, target))


"""
Knowledge check
Question 1: What is the difference between return and print?
- return sends a value back to the caller.
- print() displays a value on the screen.
Question 2: What parameters would a target-checking function need?

It needs two parameters:
- total — actual study minutes.
- target — required study minutes.
"""
