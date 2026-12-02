# 1. Shopping Discount Eligibility
# Write a Python program to check whether a customer is eligible for a discount.
# * Get the total shopping amount from the user.
# * If the amount is greater than or equal to ₹2,000 and, display "Eligible for 20% discount".
# * Otherwise, display "Not eligible for discount".

total_amount = int(input("Enter the total amount:"))
if total_amount >2000:
    print("Eligible for 20% discount")
else:
    print("Not eligible for discount")

# 2. Student Exam Eligibility
# Write a Python program to check whether a student is eligible to attend the final examination.
# * Get the student's attendance percentage and internal marks.
# * If attendance is greater than or equal to 75% and internal marks are greater than or equal to 40, display "Eligible for examination".
# * Otherwise, display "Not eligible for examination".

stud_attendance = int(input("Enter the student attendance percentage : "))
stud_internal = int(input("Enter the student internal marks : "))
if stud_attendance >=75 and stud_internal >=40:
    print("Eligible for examination")
else:
    print("Not eligible for examination")