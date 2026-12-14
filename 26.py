# 1. Employee Management
# Create an abstract class Employee with an abstract method calculate_salary(). Implement it in FullTimeEmployee and PartTimeEmployee using different salary calculations.

from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self):
        self.salary = 125 # salary per hour
        self.full_time = 8 # hours per day
        self.part_time = 3 # hourse per day
        
    @abstractmethod
    def calculate_salary(self):
        print("Salary Calculation Based on FullTime or PartTime")
        print("FullTime Working hours per day is",self.full_time,"hr")
        print("PartTime Working hours per day is",self.part_time,"hr")

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        salary = self.salary * self.full_time
        print("Full time salary per day is ₹",salary)

class PartTimeEmployee(Employee):
    def calculate_salary(self):
        salary = self.salary * self.part_time
        print("Part time salary per day is ₹",salary)

employee = Employee()
employee.calculate_salary()
fulltime = FullTimeEmployee()
fulltime.calculate_salary()
parttime = PartTimeEmployee()
parttime.calculate_salary()


# 2. Online Payment System
# Create an abstract class Payment with an abstract method make_payment(). Implement it in UPI, CreditCard, and NetBanking, each with its own payment process.

class Payment(ABC):   
    @abstractmethod
    def make_payment(self):
        pass

class UPI(Payment):
    def make_payment(self):
        print("Payment mode : UPI")
        print("Payment is done using UPI")

class CreditCard(Payment):
    def make_payment(self):
        print("Payment mode : CreditCard")
        print("Payment is done using CreditCard")

class NetBanking(Payment):
    def make_payment(self):
        print("Payment mode : NetBanking")
        print("Payment is done using NetBanking")
        
option = input("Pay Using UPI || CreditCard || NetBanking : ").lower()
pay = Payment()
upi = UPI()
credit = CreditCard()
net = NetBanking()
if option == "upi":
    upi.make_payment()
elif option == "creditcard":
    credit.make_payment()
elif option == "netbanking":
    net.make_payment()

# 3. Online Food Delivery
# Create a parent class Delivery with a method delivery_time(). Create child classes NormalDelivery and ExpressDelivery and display different delivery times.

class Delivery:
    def delivery_time(self):
        print("Delivery Option")

class NormalDelivery(Delivery):
    def delivery_time(self):
        print("Food will be delivery within 30-50 minutes")

class ExpressDelivery(Delivery):
    def delivery_time(self):
        print("Food will be delivery within 15-30 minutes")

delivery = Delivery()
delivery.delivery_time()
deliveryoption = input("Normal || Express : ").lower()
normal = NormalDelivery()
express = ExpressDelivery()

if deliveryoption == "normal":
    normal.delivery_time()
elif deliveryoption == "express":
    express.delivery_time()


# 4. Electricity Bill
# Create a parent class Electricity with a method calculate_bill(). Create child classes Domestic and Commercial and override the method to calculate their bills using different rates.

class Electricity:
    def calculate_bill(self):
        print("Electricity Bill for Domestic and Commerical areas.")

class Domestic(Electricity):
    def calculate_bill(self):
        print("Domestic Areas : ") 
        print("100-200 units: ₹ 0 ")
        print("201-400 units: ₹ 4.70 per unit")
        print("401-500 units: ₹ 6.30 per unit")
        print("501-600 units: ₹ 8.40 per unit")
        print("601-800 units: ₹ 9.40 per unit")
        print("801-1000 units: ₹ 10.50 per unit")
        print("Above 1000 units: ₹ 11.55 per unit")

class Commerical(Electricity):
    def calculate_bill(self):
        print("Commerical Areas : ") 
        print("Below 100 units: ₹ 6.65 per unit ")
        print("Above 100 units: ₹ 10.45 per unit")

electricity = Electricity()
electricity.calculate_bill()
domestic = Domestic()
commerical = Commerical()
billoption = input("Domestic || Commerical : ").lower()
if billoption == "domestic":
    domestic.calculate_bill()
elif billoption == "commerical":
    commerical.calculate_bill()
