# Scenario
# A software company is building a resource-planning tool to estimate how many days it takes to complete a project based on employee experience.
# In standard project estimation (Time and Work logic):
# A Regular Developer completes 1 work unit per day. However, different roles have different efficiency rates:
# * A Senior Developer is 2.5 times as efficient as a Regular Developer.
# * A Junior Intern is half (0.5 times) as efficient as a Regular Developer.
# Task
# Design a console application using Method Overriding to calculate the completion time for a given project:
# 1. Base Class (Developer):
# 	• Create a method CalculateCompletionDays(double totalWorkUnits) that calculates and returns the days taken assuming standard efficiency (1.0 unit/day).
# 2. Derived Class (SeniorDeveloper):
# 	• Inherit from Developer and override CalculateCompletionDays() to reflect their 2.5 units/day efficiency.
# 3. Derived Class (JuniorIntern):
# 	• Inherit from Developer and override CalculateCompletionDays() to reflect their 0.5 units/day efficiency.
# 4. Main Execution:
# 	• Given a project requiring 50 work units, create instances of each role using base class references (polymorphism) and print the number of days each would take to finish the project alone.

class Developer:
    def __init__(self):
        self.efficiency = 1 # units/day 
        self.totalWorkUnits = 50 # total units
    def CalculateCompletionDays(self):
        pass

class SeniorDeveloper(Developer):
    def CalculateCompletionDays(self):
        self.efficiency = 2.5
        time = self.totalWorkUnits/self.efficiency
        print("Total time required to completed the work by senior developer is",time,"days")

class JuniorIntern(Developer):
    def CalculateCompletionDays(self):
        self.efficiency = 0.5
        time = self.totalWorkUnits / self.efficiency
        print("Total time required to completed the work by junior intern is",time,"days")

developer = Developer()
senior = SeniorDeveloper()
junior = JuniorIntern()
senior.CalculateCompletionDays()
junior.CalculateCompletionDays()