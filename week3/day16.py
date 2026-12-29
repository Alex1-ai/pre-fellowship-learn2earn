choice = ""

while choice != "exit":
    print("\n--- Study Menu ---")
    print("1. Study Python")
    print("2. Study Machine Learning")
    print("3. Study Mathematics")
    print("Exit. Quit")

    choice = input("Enter your choice: ").strip().lower()

    if choice == "1":
        print("Studying Python...")
    elif choice == "2":
        print("Studying Machine Learning...")
    elif choice == "3":
        print("Studying Mathematics...")
    elif choice == "exit":
        print("Goodbye!")
    else:
        print("Invalid choice. Try again.")
