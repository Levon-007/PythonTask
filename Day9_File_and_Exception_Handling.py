# Exception handling
# 1. List Index Handling
# Create a list containing 5 student names.
# Get an index number from the user.
# Display the student name at that index.
# Handle the error if the user enters an invalid index.
# Handle invalid input.


student = []
for i in range(1,6):
    name = input(f"Enter name {i} : ")
    student.append(name)

index = int(input("Enter the index number to retrieve : "))
try:
    print("student name at the given index : ",student[index]) 
except IndexError:
    print("Invalid index") 


# File Handling
# 1. Student Details
# Get student name, age, and course from the user.
# Store the details in a file named student.txt
# Read and display the stored details.


name = input("Enter Name : ")
age = int(input("Enter Age : "))
course = input("Enter Course : ")

with open("student.txt","w") as file:
    file.write(f"Student Name : {name} \nStudent Age : {age} \nStudent Course : {course}")

print("Student Details")
with open("student.txt","r") as file2:
    data = file2.read()
    print(data)


# 2. Multiple Lines
# Create a file named notes.txt.
# Write 5 different sentences into the file.
# Read and display all the sentences.
# Count the total number of lines in the file.

for i in range(1,6):
    sentence = input(f"Enter the sentences {i} : ")
    with open("notes.txt","a") as file:
        file.write(f"{sentence}\n")

with open("notes.txt","r") as file2:
    data = file2.readlines()
    print("Display all the sentences form the notes.txt : ",data)
    print("Total number of lines in the file : ",len(data))
