class Vehicle:
    def __init__(self, capacity, model, max_range):
        self.capacity = capacity
        self.model = model
        self.max_range = max_range

    def program():
        print("This program is about vehicles.")
    
    def move(self):
        print("This vehicle is moving.")

    def info(self):
        print(self.capacity, self.model, self.max_range)


class Airplane(Vehicle):
    def __init__(self, capacity, model, max_range, airline):
        super().__init__(capacity, model, max_range)
        self.airline = airline

    def move(self):
        print("This airplane is moving.")

    def info(self):
        super().info()
        print(f"Airline: {self.airline}")


class Car(Vehicle):
    def __init__(self, capacity, model, max_range, fuel_type):
        super().__init__(capacity, model, max_range)
        self.fuel_type = fuel_type

    def move(self):
        print("This car is moving.")

    def info(self):
        super().info()
        print(f"Fuel Type: {self.fuel_type}")

def program():
    print("This program is about vehicles version 2.")

# vehicle1 = Vehicle(10, 10, 10)
# plane1 = Airplane(10, 10, 10, "Delta")
# car1 = Car(10, 10, 10, "Diesel")

# vehicle1.move()
# plane1.move()
# car1.move()

# vehicle1.info()
# plane1.info()
# car1.info()

Vehicle.program()
program()