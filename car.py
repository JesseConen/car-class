class Car:
    def __init__(self, brand, model, year, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.speed = 0

    def accelerate(self, amount):
        self.speed += amount
        print(f"The car is now going {self.speed} km/h.")

    def brake(self, amount):
        self.speed -= amount
        if self.speed < 0:
            self.speed = 0
        print(f"The car slowed down to {self.speed} km/h.")

    def repaint(self, new_color):
        self.color = new_color
        print(f"The car is now {self.color}.")

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}, color: {self.color}")






my_car = Car("Toyota", "Corolla", 2020, "Red")

my_car.display_info()
my_car.accelerate(30)
my_car.brake(10)
my_car.repaint("Blue")
my_car.display_info()
