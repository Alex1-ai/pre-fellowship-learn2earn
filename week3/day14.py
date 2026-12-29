minutes = int(input("Enter study minutes: "))
topic = input("Enter study topic: ")

valid_minutes = minutes >= 0
valid_topic = topic.strip() != ""

if valid_minutes and valid_topic:
    print("Valid Study Session")
else:
    print("Invalid Study Session")
