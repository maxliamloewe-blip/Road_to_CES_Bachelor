# 02. Password Strangth Checker - Project

password = str(input("Enter your password for a security test: "))
print()
while True:
  for characters in password:
    print(characters)
  if len(characters) < 12 or "@" not in characters and "#" not in characters or char.isdigit() is True and char.isalpha() is True
      print("Add a total of 12 or more characters, the special characters @ and # and imclude both number and letter")
  else:
    break
  print("Your password is strong")
