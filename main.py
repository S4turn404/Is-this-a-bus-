#Write a Python program to implement 
# Inheritance by creating a Parent Class Vehicle with a constructor that has details like name, maximum speed, and mileage. 
# Then, create a Child Class Bus that inherits Class Vehicle.
#  Finally, showcase Inheritance to display the details of the Vehicle Bus named - School Volvo.


class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

    def information(self):
        print(f"The Mileage is {self.mileage}, the max speed is {self.max_speed} and it is called {self.name}.")

class Bus(Vehicle):
    pass

transportation = Bus("School Volvo", "300", "20 miles per gallon")
transportation.information()