
# Transport Fare Calculator

# Fixed fare per passenger
fare = 250

# Ask the user for the number of passengers
passengers = int(input("Enter the number of passengers: "))

# Validate passenger count
if passengers <= 0:
    print("Passenger count must be positive.")

else:
    # Calculate total fare
    total_cost = passengers * fare

    # Display the result
    print(f"Number of passengers: {passengers}")
    print(f"Fare per passenger: ₦{fare}")
    print(f"Total transport fare: ₦{total_cost}")
