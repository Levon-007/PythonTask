# Encapsulation
# Student Marks
# Create a class Student to manage a student's marks.
# Requirements:
# Create private variables __name and __marks.
# Initialize the values using the constructor.
# Create a method update_marks() to update the marks.
# Create a method display_details() to display the student name and marks.
# Try modifying the private marks variable directly outside the class.

class Student:
    
    def __init__(self):
        self.__name = "levon"
        self.__marks = 80

    def update_marks(self):
        self.__marks = 79

    def display_details(self):
        print("Student Name : ",self.__name)
        print("Student Marks : ",self.__marks)

student = Student()
student.update_marks()
student.__marks = 60 # Value will not change because private variable cannot modified outside the class.
student.display_details()

# Inheritance
# Create a Python program based on the following requirements:
# 1. Create a class named Vehicle with:
# Brand name
# Model name
# A method to display vehicle details.
# 2. Create a class named Car with:
# Fuel type
# Number of seats
# A method to display car details.
# 3. Create a class named Bike with:
# Engine capacity
# Mileage
# A method to display bike details.
# 4. Both Car and Bike should reuse the common details from the Vehicle class.
# 5. Create objects for Car and Bike and display all their details.
# Additional Requirements:
# Use __init__() construcor.
# Use super() wherever appropriate.
# Avoid repeating common code.

class Vehicle:
    
    def __init__(self):
        self.brand = "Bavarian Motor Works"
        self.model = ""

    def vehicle_details(self):
        print("Brand Name : ",self.brand)
        

class Car(Vehicle):
    
    def __init__(self):
        self.fuel = "petrol"
        self.seat = 5
        super().__init__()
    
    def car_details(self):
        self.brand = "BMW"
        self.model = "M5"
        print("Brand Name : ",self.brand)
        print("Model Name : ",self.model)
        print("Fuel Type : ",self.fuel)
        print("No of seats : ",self.seat)


class Bike(Vehicle):
    
    def __init__(self):
        self.engine = "895cc"
        self.mileage = "32kmpl"
        super().__init__()
    
    def bike_details(self):
        self.brand = "BWM"
        self.model = "F 900 GS"
        print("Brand Name : ",self.brand)
        print("Model Name : ",self.model)
        print("Engine Capacity : ",self.engine)
        print("Mileage : ",self.mileage)

vehicle = Vehicle()
car = Car()
bike = Bike()
vehicle.vehicle_details()
car.car_details()
bike.bike_details()