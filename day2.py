def transport_fare(fare_per_person, passengers):
    """
    Calculates the total transport fare based on the fare per person and the number of passengers.

    """
    if passengers <= 0 or fare_per_person < 0:
        print("Number of passengers or fare must be greater than zero.")
    total_fare = fare_per_person* passengers

    return total_fare


print(transport_fare(10, 5))

print(transport_fare(15, 3))
print(transport_fare(20,0))
