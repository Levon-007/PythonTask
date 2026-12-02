# 1.Get the student's first name and last name from the user.
Student_Firstname = input("Enter Student First Name: ")
Student_Lastname = input("Enter Student Last Name: ")

# 2.Combine both names using a string operator.
print(Student_Firstname + " " + Student_Lastname)

# 3.Display the full name using string formatting.
print(f"{Student_Firstname} {Student_Lastname}")

# 4.Display the full name in uppercase and lowercase using string methods.
fullname = Student_Firstname + " " + Student_Lastname
print(fullname.upper())
print(fullname.lower())

# 5.Display the total number of characters using len().
print(len(fullname))

# 6.Print each character of the full name separately using a loop.
for i in range(0,len(fullname)):
    print(fullname[i])

# 7.Skip spaces while printing characters using continue.
for char in fullname:
    if char == " ":
        continue
    print(char,end="")

# 8.Check whether the full name starts with a particular letter using a conditional statement.

# 8.1 using startswith method
target = input("\nEnter a character to check the first letter : ").lower()
if fullname.lower().startswith(target):
    print("Yes start with the letter " + target)
else:
    print("No did\'nt start with the letter " + target)

# 8.2 using index
if fullname[0].lower() == target.lower():
    print("Yes start with the letter " + target)
else:
    print("No did\'nt start with the letter " + target)

# 9.Display the first 3 characters and last 3 characters using slicing.
print(fullname[:3])
print(fullname[-3:])