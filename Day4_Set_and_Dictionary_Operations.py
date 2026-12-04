# Task 1: Unique Number Analyzer (Set)
# Write a Python program to manage and analyze a collection of numbers using a set.
# Requirements:
# Get 10 numbers from the user and store them in a set.

set_list = []
for i in range(1,11):
    n = int(input(f"Enter the number {i} : "))
    set_list.append(n)
unique_set = set(set_list)

# Display all unique numbers.

print(unique_set)

# Add a new number using add().

unique_set.add(int(input("Enter the number to add in the set : ")))
print(unique_set)

# Remove a particular number using remove() or discard().

unique_set.remove(int(input("Enter the number to remove from the set : ")))
print(unique_set)

# Check whether a given number exists in the set using the in operator.

n = int(input("Enter the number to check for availability : "))
if n in unique_set:
    print(f"The number {n} exists in the set")
else:
    print(f"The number {n} does not exist in the set")

# Create another set containing 5 numbers.

new_set_list = []
for i in range(1,6):
    n1 = int(input(f"Enter the number {i} : "))
    new_set_list.append(n1)

new_unique_set = set(new_set_list)
print(new_unique_set)

# Find the union of both sets.

print("Union of two sets : ",unique_set.union(new_unique_set))

# Find the intersection of both sets.

print("Intersection of two sets : ",unique_set.intersection(new_unique_set))

# Find the difference between the two sets.

print("Difference between two sets : ",unique_set.symmetric_difference(new_unique_set))

# Display the total number of unique elements using len().

combined_set = unique_set.union(new_unique_set)
print("Total number of unique numbers : ",len(combined_set))


# Task 2: Employee Details Management (Dictionary)
# Write a Python program to store and manage employee details using a dictionary.
# Requirements:
# Create a dictionary with employee ID, name, age, department, and salary.

employee_details ={
    "ID" : 101,
    "Name" : "Levon",
    "Age" : 22,
    "Department" : "IT",
    "Salary" : 500000
}

# Display all employee details.

print("Employee Details : ",employee_details)

# Access and display the employee's name and salary using keys.

print("Employee Name : ",employee_details["Name"])
print("Employee Salary : ",employee_details["Salary"])

# Add a new key called experience with a value.

employee_details["Experience"] = 2
print("Employee Details After Adding Experience : ",employee_details)

# Update the employee's salary.

employee_details["Salary"] = 800000
print("Employee Details After Salary update : ",employee_details)

# Remove the age key using pop().

employee_details.pop("Age")
print("Employee Details After Removing Age : ",employee_details)

# Display all keys using keys().

print(employee_details.keys())

# Display all values using values().

print(employee_details.values())

# Display both keys and values using items() and a loop.

print(employee_details.items())

# Check whether the key department exists in the dictionary using a conditional statement.

if "Department" in employee_details:
    print("Department is exist in the dictionary")
else:
    print("Department is not exist in the dictionary")
    


