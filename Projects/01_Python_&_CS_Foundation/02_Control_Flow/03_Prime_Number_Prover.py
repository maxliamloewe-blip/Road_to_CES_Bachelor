# 03. Prime Number Prover 

while True:
  number = int(input("Enter a number: "))
  if number == 0 or number == 1:
        print("0 and 1 do not count")
  else: 
      for i in range(2,number):
            prove = number % i
            if prove == 0:
             print(f"{number} is a composite number")
             break
      else:
       print(f"{number} is a prime number")
  if exit == "Yes":
   break
  else:
   continue
