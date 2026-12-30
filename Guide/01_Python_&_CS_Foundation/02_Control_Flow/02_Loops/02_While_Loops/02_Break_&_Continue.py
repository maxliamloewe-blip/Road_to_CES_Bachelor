# 01. Break & Continue

number = 0

while number < 10:
  if number == 3:
    continue
  number += 1
  print(number)
  if number == 6:
    break

# While continue skips a sequence, break breaks ouof a sequence ( Lime 5 - 11 ).

# Positioning matter: if continue was after the addittion assignment, nothing would change ( Line 6 - 9 ).
