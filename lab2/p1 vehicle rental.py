class Vehicle:

    total_vehicles = 0

    def __init__(self, vehicle_id, brand, model, rental_price_per_day, is_rented):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.rental_price_per_day = rental_price_per_day
        self.is_rented = False
        Vehicle.total_vehicles += 1


    def rent(self):
        if not self.is_rented:
            self.is_rented = True
            print("the vehicle is now rented")
        else:
            print("this vehicle is already rented")

    def return_vehicle(self):
        if self.is_rented:
            self.is_rented = False
            print("the vehicle is now available for rent")
        else:
            print("you can't return a vehicle that is not rented")

    def calculate_rental_cost(self, days):
        rental_cost = self.rental_price_per_day * days
        return rental_cost

    def get_details(self):
        if self.is_rented:
            status = "rented"
        else:
            status = "available"

        return f"the car brand and model is {self.brand} {self.model} \n the rental cost is {self.rental_price_per_day} and the car status is {status}"
        print(f"the rental cost is {self.rental_price_per_day}")

class Car(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, is_rented, num_doors):
        super(). __init__(vehicle_id, brand, model, rental_price_per_day)
        self.num_doors = num_doors
        self.multiplier = 1

    def calculate_rental_cost(self, days):
        rental_cost = self.rental_price_per_day * self.multiplier * days
        return rental_cost

    def get_details(self):
        return super().get_details() + f"the vehicle is Car that have {self.num_doors} doors"

class Motorcycle(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, is_rented, engine_cc):
        super(). __init__(vehicle_id, brand, model, rental_price_per_day, is_rented)

        self.engine_cc = engine_cc
        self.multiplier = 0.7

    def calculate_rental_cost(self, days):
        rental_cost = super().calculate_rental_cost(days)  * self.multiplier

    def get_details(self):
        super().get_details() + f"the vehicle is a Motorcycle that have {self.engine_cc} CC engine"

class Truck(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, is_rented, cargo_capacity_tons):
        super().__init__(vehicle_id, brand, model, rental_price_per_day, is_rented)

        self.cargo_capacity_tons = cargo_capacity_tons
        self.multiplier = 1.5

    def calculate_rental_cost(self, days):
        rental_cost = super().calculate_rental_cost(days) * self.multiplier

    def get_details(self):
        super().get_details() + f" the vehicle is a truck with {self.cargo_capacity_tons} cargo tons"


def main():
    car = Vehicle(1, "skoda", "superb", 100, False)
    print(car.get_details())

if __name__ == '__main__':
    main()




