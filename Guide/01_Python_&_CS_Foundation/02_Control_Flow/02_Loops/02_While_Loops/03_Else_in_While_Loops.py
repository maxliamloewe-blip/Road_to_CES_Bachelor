# 03. 

budget = float(input("What us your budget: "))
add = added = float(input("How much money do you want to add to your card: "))
card = float(input("How much money do you have on your card: "))

while add > 0:
  budget -= 0.01
  add -= 0.01
  card += 0.01
else:
  print("You have succesfully added",added,"to your card")
  print("Your card is up to",card,"and your budget is down to",budget)

# Else can be used in while loops without if conditions ( Line 7 - 13 ).

# Elee executes actions when the loop is stopped ( Line 11 - 13 ).
