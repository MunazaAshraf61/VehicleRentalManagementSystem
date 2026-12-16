import csv
from abc import ABC, abstractmethod

#AbstractBaseClass
class Vehicle(ABC):
    def __init__(self, vehicle_id, name, rent_per_day):
        self.vehicle_id = vehicle_id
        self.name = name
        self.rent_per_day = rent_per_day
        self.available = True
    @abstractmethod
    def display(self):
        pass

#CarClass
class Car(Vehicle):
    def display(self):
        print(f"{self.vehicle_id} - Car - {self.name} - Rs.{self.rent_per_day}/day")

#BikeClass
class Bike(Vehicle):
    def display(self):
        print(f"{self.vehicle_id} - Bike - {self.name} - Rs.{self.rent_per_day}/day")


#RentalClass
class Rental:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

        with open("vehicles.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                vehicle.vehicle_id,
                vehicle.name,
                vehicle.rent_per_day,
                type(vehicle).__name__
            ])

        print("Vehicle added successfully!")

    def show_vehicles(self):
        print("\nAvailable Vehicles:")
        for vehicle in self.vehicles:
            if vehicle.available:
                vehicle.display()

    def rent_vehicle(self):
        try:
            vehicle_id = input("Enter Vehicle ID: ")
            days = int(input("Enter number of rental days: "))

            if days <= 0:
                print("Days must be greater than zero.")
                return

            for vehicle in self.vehicles:
                if vehicle.vehicle_id == vehicle_id:
                    if vehicle.available:
                        amount = vehicle.rent_per_day * days
                        vehicle.available = False

                        with open("rentals.csv", "a", newline="") as file:
                            writer = csv.writer(file)
                            writer.writerow([
                                vehicle_id,
                                vehicle.name,
                                days,
                                amount,
                                "Rented"
                            ])

                        print("Vehicle rented successfully!")
                        print("Total Rental Charges: Rs.", amount)
                    else:
                        print("Vehicle is already rented.")
                    return

            print("Vehicle not found.")

        except ValueError:
            print("Please enter a valid number of days.")

    def return_vehicle(self):
        vehicle_id = input("Enter Vehicle ID to return: ")

        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                if not vehicle.available:
                    vehicle.available = True

                    with open("rentals.csv", "a", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerow([
                            vehicle_id,
                            vehicle.name,
                            "",
                            "",
                            "Returned"
                        ])

                    print("Vehicle returned successfully!")
                else:
                    print("This vehicle was not rented.")
                return

        print("Vehicle not found.")


#MainProgram
rental = Rental()
#SampleVehicles
rental.add_vehicle(Car("V101", "Swift", 1500))
rental.add_vehicle(Bike("V102", "Pulsar", 500))

while True:
    print("\nVEHICLE RENTAL MANAGEMENT SYSTEM")
    print("1. Add Vehicle")
    print("2. Show Available Vehicles")
    print("3. Rent Vehicle")
    print("4. Return Vehicle")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        vehicle_id = input("Enter Vehicle ID: ")
        name = input("Enter Vehicle Name: ")
        rent = float(input("Enter Rent Per Day: "))

        if rent <= 0:
            print("Rent must be greater than zero.")
            continue

        vehicle_type = input("Enter type (Car/Bike): ").lower()

        if vehicle_type == "car":
            rental.add_vehicle(Car(vehicle_id, name, rent))
        elif vehicle_type == "bike":
            rental.add_vehicle(Bike(vehicle_id, name, rent))
        else:
            print("Invalid vehicle type.")

    elif choice == "2":
        rental.show_vehicles()

    elif choice == "3":
        rental.rent_vehicle()

    elif choice == "4":
        rental.return_vehicle()

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Try again.")