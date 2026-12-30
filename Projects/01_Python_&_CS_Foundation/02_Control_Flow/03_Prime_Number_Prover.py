# 03. Prime Number Prover 

while True:
  number = int(input("Enter a number: ")
    for i in range(1,101):
      prove = number % i
      if number == 0 or number == 1:
        print("0 and 1 do not count")
        exit = str(input("Do you want to exit ( Yes or No ): "))
      elif prove == 0:
        print(f"{j} is a composite number")
        exit = str(input("Do you want to exit ( Yes or No): ")
      elif prove not == 0:
        print(f"{j} is a prime number")
        exit = str(input("Do you want to exit ( Yes or No): "))
      if exit == "Yes":
        break
