# 01. Account - Project

print("Create an account")
print()
name = str(input("Create your name: "))
password = str(input("Create a password: "))
print()
attempts = 3 
while True:
  name_sign_in = str(input("Enter your name: "))
  password_sign_in = str(input("Enter yor name: "))
  if attempts == 0:
    print("Try again tomorrow")
  elif name_sign_in != name and password_sign_in != password:
    attempts -= 1 
    print("Name and password are incorrect. Try again")
    name_sign_in = str(input("Enter your name: "))
    password_sign_in = str(input("Enter your password: "))
  elif name_sign_in != name or password_sign_in != password:
    attempts -= 1
    print("Name or password is incorrect. Try again"))
    name_sign_in = str(input("Enter your name: "))
    password_sign_in = str(input("Enter your password: "))
  else:
    print("Welcome to your account")
