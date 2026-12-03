#Task 1: Student Marks Management (List)
from itertools import product

# Write a Python program to manage and analyze the marks of students using a list.
# Requirements:

# Get marks of 5 students from the user and store them in a list.

mark = []
for i in range(1,6):
    n = int(input(f"Enter mark of the student {i} : "))
    mark.append(n)

# Display all the marks.

print(mark)

# Add a new student's mark using append().

mark.append(int(input(f"Enter mark of the student : ")))
print(mark)

# Insert a mark at the second position using insert().

mark.insert(1,int(input(f"Enter mark of the student to store in second position : ")))
print(mark)

# Remove a particular mark using remove().

n=int(input("Enter the mark of the student to delete : "))
mark.remove(n)
print(mark)

# Display the highest and lowest marks using max() and min().

highest_mark = max(mark)
lowest_mark = min(mark)
print("Highest Mark : ",highest_mark)
print("Lowest Mark : ",lowest_mark)

# Calculate the total and average marks.

avg_mark = sum(mark)/len(mark)
print("Average Mark : ",avg_mark)

# Sort the marks in ascending order.

#sort using sort()
mark.sort()
print("Sort using sort() in asc order : ",mark)

#sort using sorted
sorted_mark = sorted(mark)
print("Sort using sorted in asc order : ",sorted_mark)

# Count how many students scored above 75.

student_count = 0
for i in mark:
    if i > 75:
        student_count += mark.count(i)
print("How many students scored marks above 75 : ",student_count)

# Display only the marks greater than or equal to 50 using a loop and conditional statement.

new_markList = []
for i in mark:
    if i >= 50:
        new_markList.append(i)
print("Marks scored by students greater than or equal to 50 : ",new_markList)


# Task 2: Shopping Cart Management (Tuple)
# Write a Python program to manage shopping cart items using a tuple.
# Requirements:

# Create a tuple containing 5 product names.

item = []
for i in range(1,6):
    product = input(f"Enter product {i} : ")
    item.append(product)

product_items = tuple(item)

# Display all the products.

print("Total Products : ",product_items)

# Display the first and last products using indexing.

print("First Product : ",product_items[0])
print("Last Product : ",product_items[-1])

# Display the first 3 products using slicing.

print("First 3 products : ",product_items[:3])

# Check whether a particular product is available using the in operator.

n = input("Enter the product to check for availability : ")
for item in product_items:
    if n in item:
        print(n,"is available in the product items list")

# Count how many times a particular product appears using count().

product_count = input("Enter the product to find its quantity : ")
print(f"Quantity of the product {product_count} : ",product_items.count(product_count))

# Find the position of a product using index().

position = input("Enter the product to check its position : ")
print(f"Position of the product {position} : ",product_items.index(position))


# Concatenate another tuple containing 2 new products with the existing tuple.

new_product = []
for item in range(0,2):
    new_item = input(f"Enter the new product {item+1} : ")
    new_product.append(new_item)
new_product_items = tuple(new_product)
print("New Products : ",new_product_items)
total_product_items = product_items + new_product_items
print("Total Products : ",total_product_items)

# Repeat the tuple twice using the * operator.

repeat_product = total_product_items *2
print("Repeated Products : ",repeat_product)

# Iterate through the tuple and display each product separately.

print("Displaying All product separately : ")
for item in total_product_items:
    print(f"product_items : ",item)