
# Ask for the learner's name
name = input("Enter your name: ")

# Remove extra spaces
cleaned_name = name.strip()

# Ask for study duration
minutes = int(input("Enter study minutes: "))

# Generate a personalised report
report = f"{cleaned_name} studied for {minutes} minutes."

# Display the report
print(report)
