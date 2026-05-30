# Password System V1
# Features:
# - Password creation
# - Retry option
# - Forgot password option
# - Access granted on correct password

key = input("create password: ")
password = input("Enter password: ")

while pas != key:
    option = input("access denied(choose option 1 or 2):\n1)retry\n2)forget password\n")
    
    if option == "1": 
        password = input("Enter password")
    
    elif option == "2":
        key = input("create new password: ")
        password = input("Enter password: ")

print("access granted!")