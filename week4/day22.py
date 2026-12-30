topics = [
    "python",
    "ai",
    "python",
    "machine learning",
    "ai",
    "deep learning"
]

unique_topics = set(topics)

print("Unique topics:", unique_topics)
print("Total unique topics:", len(unique_topics))

if "python" in unique_topics:
    print("Python is in the study list.")
else:
    print("Python is not in the study list.")


"""
Question 1: What information is lost when converting a list to a set?
- Duplicate entries.
- The original ordering.
- Information about how many times each item appeared.
Question 2: What problem is a set well suited to?
- Removing duplicates.
- Finding unique values.
- Checking whether an item exists.
- Comparing collections of unique items.
"""
