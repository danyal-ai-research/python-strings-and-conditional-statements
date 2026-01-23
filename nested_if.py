# Write a program that asks the user to enter:
# A username
# A password
# Then, use nested if statements to check the following conditions:

username = input("Enter the username : ")
password = input("Enter the password : ")

if username == "success":
    if password == "050805":
        print("Login Successful ")
    else:
        print("Wrong Password ")
else:
    print("Wrong Username ")
