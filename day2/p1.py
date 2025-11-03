""" Problem 1: Vehicle Rental System (OOP - Beginner) """


class Vehicle:
    total_vehicles = 0

    def __init__(self, vehicle_id, brand, model, rental_price_per_day):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.rental_price_per_day = rental_price_per_day
        self.is_rented = False
        Vehicle.total_vehicles += 1

    def rent(self):
        if self.is_rented:
            return "Vehicle is already rented"
        self.is_rented = True
        return self.is_rented

    def return_vehicle(self):
        self.is_rented = False
        return self.is_rented

    def calculate_rental_cost(self, days):
        cost = self.rental_price_per_day * days
        return f"Rental cost for {days}: ${cost}"

    def get_details(self):
        return f"Vehicle id: {self.vehicle_id}.\nBrand: {self.brand}.\nModel: {self.model}."

    @staticmethod
    def check_total_vehicles():
        return f"Total vehicals: {Vehicle.total_vehicles}"


class Car(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, num_doors):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.num_doors = num_doors

    def calculate_rental_cost(self, days):
        cost = (self.rental_price_per_day * days) * 1.0
        return f"Rental cost for {days}: ${cost}"

    def get_details(self):
        return f"Car id: {self.vehicle_id}.\nCar Brand: {self.brand}.\nCar Model: {self.model}."


class Motorcycle(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, engin_cc):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.engin_cc = engin_cc

    def calculate_rental_cost(self, days):
        cost = (self.rental_price_per_day * days) * 0.7
        return "Rental cost for {days}: ${cost}"

    def get_details(self):
        return f"Motorcycle id: {self.vehicle_id}.\nMotorcycle Brand: {self.brand}.\nMotorcycle Model: {self.model}."


class Truck(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, cargo_capacity_tons):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.cargo_capacity_tons = cargo_capacity_tons

    def calculate_rental_cost(self, days):
        cost = (self.rental_price_per_day * days) * 1.5
        return f"Rental cost for {days}: ${cost}"

    def get_details(self):
        return f"Truck id: {self.vehicle_id}.\nTruck Brand: {self.brand}.\nTruck Model: {self.model}."


# Create vehicles
car = Car("V001", "Toyota", "Camry", 50, 4)
motorcycle = Motorcycle("V002", "Harley", "Street 750", 40, 750)
truck = Truck("V003", "Ford", "F-150", 80, 2.5)

# Rent a vehicle
car.rent()
print(car.is_rented)  # Output: True


# Calculate rental cost
cost = car.calculate_rental_cost(5)
print(cost)


# Get details
print(motorcycle.get_details())


# Try to rent already rented vehicle car.rent()
# Output: Vehicle is already rented
print(car.rent())


# Return vehicle
car.return_vehicle()
print(car.is_rented)  # Output: False


# Check total vehicles
print(f"Total vehicles: {Vehicle.total_vehicles}")
# Output: Total vehicles: 3
