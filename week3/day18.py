sessions = []


def add_session():
    try:
        minutes = int(input("Enter study duration in minutes: "))

        if minutes < 0:
            print("Duration cannot be negative.")
        else:
            sessions.append(minutes)
            print(f"{minutes} minutes added successfully!")

    except ValueError:
        print("Please enter a valid number.")


def list_sessions():
    if not sessions:
        print("No study sessions recorded yet.")
    else:
        print("\nYour study sessions:")

        for index, minutes in enumerate(sessions, start=1):
            print(f"Session {index}: {minutes} minutes")


def show_total():
    total = sum(sessions)
    print(f"Total study time: {total} minutes")


def main():
    while True:
        print("\n===== STUDY LOG =====")
        print("1. Add study session")
        print("2. List study sessions")
        print("3. Show total study time")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_session()

        elif choice == "2":
            list_sessions()

        elif choice == "3":
            show_total()

        elif choice == "4":
            print("Goodbye! Keep learning.")
            break

        else:
            print("Invalid option. Please try again.")


main()
