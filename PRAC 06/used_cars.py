"""
CP1404/CP5632 Practical
Client code to use the Car class with name, fuel and odometer.
"""

from car import Car


def main():
    """Demo test code to show how Car class works."""

    # Existing example car
    my_car = Car("My Car", 180)
    my_car.drive(30)
    print(f"Car has fuel: {my_car.fuel}")
    print(my_car)

    # NEW: limo object with 100 fuel
    limo = Car("Limo", 100)

    # Add 20 more units of fuel
    limo.add_fuel(20)

    # Print limo fuel
    print(f"Limo fuel: {limo.fuel}")

    # Attempt to drive 115km
    distance_driven = limo.drive(115)
    print(f"Limo attempted 115km, actually drove {distance_driven}km")

    # Print limo using __str__
    print(limo)


main()
