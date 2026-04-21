class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = 0

    def drive(self, miles):
        self.mileage += miles

    def describe_car(self):
        print(f"This car is a {self.year} {self.brand} {self.model} with {self.mileage} miles.")

class Bike:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = 0

    def drive(self, miles):
        self.mileage += miles

    def describe_bike(self):
        print(f"This bike is a {self.year} {self.brand} {self.model} with {self.mileage} miles.")

class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_size):
        super().__init__(brand, model, year)
        self.battery_size = battery_size
        self.charge_level = 100

    def describe_battery(self):
        print(f"This car has a {self.battery_size} kWh battery with {self.charge_level}% charge.")

    def charge_battery(self):
        self.charge_level = 100

    def use_battery(self, amount):
        self.charge_level -= amount

class ElectricBike(Bike):
    def __init__(self, brand, model, year, battery_size):
        super().__init__(brand, model, year)
        self.battery_size = battery_size
        self.charge_level = 100

    def describe_battery(self):
        print(f"This bike has a {self.battery_size} kWh battery with {self.charge_level}% charge.")

    def charge_battery(self):
        self.charge_level = 100

    def use_battery(self, amount):
        self.charge_level -= amount

my_car = Car('Toyota', 'Corolla', 2015)
my_car.drive(100)
my_car.describe_car()

my_bike = Bike('Honda', 'CBR500R', 2020)
my_bike.drive(50)
my_bike.describe_bike()

my_electric_car = ElectricCar('Tesla', 'Model 3', 2022, 75)
my_electric_car.drive(200)
my_electric_car.describe_car()
my_electric_car.describe_battery()

my_electric_bike = ElectricBike('Zero', 'SR', 2021, 14.4)
my_electric_bike.drive(100)
my_electric_bike.describe_bike()
my_electric_bike.describe_battery()

my_electric_car.use_battery(20)
my_electric_car.describe_battery()
my_electric_car.charge_battery()
my_electric_car.describe_battery()

my_electric_bike.use_battery(10)
my_electric_bike.describe_battery()
my_electric_bike.charge_battery()
my_electric_bike.describe_battery()