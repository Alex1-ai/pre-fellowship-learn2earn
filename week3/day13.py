minutes = int(input("Enter study minutes: "))
target = int(input("Enter target minutes: "))

if minutes == 0:
    print("Not Started")
elif minutes >= target:
    print("Completed")
else:
    print("In Progress")
