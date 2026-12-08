# Simple ATM Security Check
# The Goal
# You will create two functions:
# check_pin(entered_pin): Checks if the PIN number is correct and returns True or False.
# bank_action(action_type, entered_pin): Calls the check_pin function, and based on whether it gets True or False, it either lets the user check their balance or withdraw money (without needing to return anything).
# Step-by-Step Instructions
# Step 1: Create the PIN Check Function
# Name your function check_pin.
# It should accept one parameter: entered_pin.
# Inside this function, write an if condition with a correct PIN (for example, 1234).
# If the entered PIN matches your correct PIN, return True. Otherwise, return False.
# Step 2: Create the Bank Action Function
# Name your function bank_action.
# It should accept two parameters: action_type (like "balance" or "withdraw") and entered_pin.
# Important: This function does not need to return anything (return is not required here).
# Inside this function:
# Call your check_pin function by passing the entered_pin to it, and store the result in a variable (for example: result = check_pin(entered_pin)).
# Check that variable:
# If result is True, check what the user wants to do. If they chose "balance", print the balance. If they chose "withdraw", print a success message for the withdrawal.
# If result is False, print an error message like "Incorrect PIN, access denied."

def check_pin(entered_pin):
    if entered_pin == 1234:
        return True
    else:
        return False
pin = int(input("Enter the pin : "))
result = check_pin(pin)

def bank_action(action_type,entered_pin):
    if action_type == "balance":
        print("Balance amount.")
    elif action_type =="withdraw" :
        print("Withdraw is successful")
    
if result:
    option = input("Balance || Withdraw : ").lower()
    bank_action(option,pin)
else:
    print("Incorrect PIN, access denied.")







