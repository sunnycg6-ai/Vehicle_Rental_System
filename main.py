import json
import os


# Vehicle Class
class Vehicle:
    def __init__(self, vehicle_id, vehicle_type, model, rate):
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type
        self.model = model
        self.rate = rate
        self.available = True

    def display(self):
        status = "Available" if self.available else "Rented"
        print(
            f"{self.vehicle_id} | {self.vehicle_type} | "
            f"{self.model} | Rs. {self.rate}/day | {status}"
        )

    def to_dict(self):
        return {
            "vehicle_id": self.vehicle_id,
            "vehicle_type": self.vehicle_type,
            "model": self.model,
            "rate": self.rate,
            "available": self.available
        }


# Rental Class
class Rental:
    def __init__(self, customer, days, bill):
        self.customer = customer
        self.days = days
        self.bill = bill

    def to_dict(self):
        return {
            "customer": self.customer,
            "days": self.days,
            "bill": self.bill
        }


# Main Management Class
class VehicleRentalSystem:
    def __init__(self):
        self.vehicles = []
        self.rentals = {}
        self.load_data()

    # Save data in file
    def save_data(self):
        data = {
            "vehicles": [v.to_dict() for v in self.vehicles],
            "rentals": {
                vehicle_id: rental.to_dict()
                for vehicle_id, rental in self.rentals.items()
            }
        }

        with open("vehicles.txt", "w") as file:
            json.dump(data, file, indent=4)

    # Load data from file
    def load_data(self):
        if os.path.exists("vehicles.txt"):
            try:
                with open("vehicles.txt", "r") as file:
                    data = json.load(file)

                for item in data.get("vehicles", []):
                    vehicle = Vehicle(
                        item["vehicle_id"],
                        item["vehicle_type"],
                        item["model"],
                        item["rate"]
                    )
                    vehicle.available = item["available"]
                    self.vehicles.append(vehicle)

                for vehicle_id, item in data.get("rentals", {}).items():
                    self.rentals[vehicle_id] = Rental(
                        item["customer"],
                        item["days"],
                        item["bill"]
                    )

            except (json.JSONDecodeError, KeyError, TypeError):
                print("Data file is invalid. Starting with empty records.")

    # Add a new vehicle
    def add_vehicle(self):
        print("\n--- Add Vehicle ---")

        vehicle_type = input("Enter vehicle type (Car/Bike): ").strip().title()

        if vehicle_type not in ["Car", "Bike"]:
            print("Invalid vehicle type.")
            return

        model = input("Enter vehicle model: ").strip()

        if not model:
            print("Model cannot be empty.")
            return

        try:
            rate = float(input("Enter rate per day: "))

            if rate <= 0:
                print("Rate must be greater than zero.")
                return

        except ValueError:
            print("Please enter a valid rate.")
            return

        vehicle_id = f"V{len(self.vehicles) + 1}"

        vehicle = Vehicle(vehicle_id, vehicle_type, model, rate)
        self.vehicles.append(vehicle)

        self.save_data()

        print(
            f"Vehicle added. ID: {vehicle_id} | "
            f"{vehicle_type} | {model} | Rs. {rate:g}/day | Available"
        )

    # Display available vehicles
    def show_vehicles(self):
        print("\n--- Vehicle List ---")

        if not self.vehicles:
            print("No vehicles available in the system.")
            return

        for vehicle in self.vehicles:
            vehicle.display()

    # Rent a vehicle
    def rent_vehicle(self):
        print("\n--- Rent Vehicle ---")

        vehicle_id = input("Enter Vehicle ID: ").strip().upper()

        vehicle = None

        for v in self.vehicles:
            if v.vehicle_id == vehicle_id:
                vehicle = v
                break

        if vehicle is None:
            print("Vehicle ID not found.")
            return

        if not vehicle.available:
            print(f"Vehicle {vehicle_id} is not available.")
            return

        customer = input("Enter customer name: ").strip()

        if not customer:
            print("Customer name cannot be empty.")
            return

        try:
            days = int(input("Enter number of days: "))

            if days < 1:
                print("Days must be 1 or more.")
                return

        except ValueError:
            print("Please enter a valid number of days.")
            return

        bill = vehicle.rate * days

        if days >= 7:
            discount = bill * 0.10
            bill = bill - discount
            print("10% discount applied.")

        rental = Rental(customer, days, bill)

        self.rentals[vehicle_id] = rental
        vehicle.available = False

        self.save_data()

        print(
            f"{vehicle_id} rented to {customer} for {days} days. "
            f"Bill: Rs. {bill:g}"
        )

    # Return a vehicle
    def return_vehicle(self):
        print("\n--- Return Vehicle ---")

        vehicle_id = input("Enter Vehicle ID: ").strip().upper()

        vehicle = None

        for v in self.vehicles:
            if v.vehicle_id == vehicle_id:
                vehicle = v
                break

        if vehicle is None:
            print("Vehicle ID not found.")
            return

        if vehicle.available:
            print(f"Vehicle {vehicle_id} is already available.")
            return

        if vehicle_id in self.rentals:
            del self.rentals[vehicle_id]

        vehicle.available = True

        self.save_data()

        print(f"{vehicle_id} returned. Status: Available")

    # Main menu
    def menu(self):
        while True:
            print("\n===== VEHICLE RENTAL MANAGEMENT SYSTEM =====")
            print("1. Add Vehicle")
            print("2. Rent Vehicle")
            print("3. Return Vehicle")
            print("4. View Vehicles")
            print("5. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_vehicle()

            elif choice == "2":
                self.rent_vehicle()

            elif choice == "3":
                self.return_vehicle()

            elif choice == "4":
                self.show_vehicles()

            elif choice == "5":
                self.save_data()
                print("Thank you for using Vehicle Rental System!")
                break

            else:
                print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    system = VehicleRentalSystem()
    system.menu()