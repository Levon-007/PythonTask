# Imagine you are building a basic banking or student portal. Users perform three actions that require verification:
#  Login → Check username and password
# Download Document → Check password
# View Statement → Check password
# Your Goal: Create a single function named password_check that handles all three cases. First ask the user whether they want to login, download, or view, pass the right arguments into password_check, and print a clear success or failure message.
# Daily Attempt Limit Rule:
# Only 3 attempts are allowed per day.
# If the user fails 3 attempts, print: "Today's limit is over, continue tomorrow." and stop further attempts.
# Show how many attempts are left after each failed try


def password_check(username="",password="",downloadpass="",viewpass=""):
    if (username == "admin12" and password == "admin@123") or (downloadpass == "admindown@123") or (viewpass=="adminview@123"):
        return True
    else:
        return False

user_option = input("userlogin || download || view : ")

if user_option.lower() == "userlogin":
    for i in range(3,0,-1):
        username = input("User Name : ")
        password = input("Password :")
        result = password_check(username=username,password=password)
        if result:
            print("Login Sucessful")
            break

        else:
            if i>1:
                print(f"Login Failed. Only have {i-1} more attempts to login")
            else:
                print("Today's limit is over, continue Tomorrow.")

elif user_option.lower() == "download":
    for i in range(3,0,-1):
        download = input("Download Password : ")    
        result = password_check(downloadpass=download)
        if result:
            print("Download Started Sucessfully.")
            break
        else:
            if i>1:
                print(f"Download Failed. Only have {i-1} more attempts to login")
            else:
                print("Today's limit is over, continue Tomorrow.")   

elif user_option.lower() == "view":
    for i in range(3,0,-1):
        view = input("View Password : ")
        result = password_check(viewpass=view)
        if result:
            print("View Document.")
            break
        else:
            if i>1:
                print(f"View Failed. Only have {i-1} more attempts to login")
            else:
                print("Today's limit is over, continue Tomorrow.")  
else:
    print("Invalid Option")          
          


