# 03. Break & Continue

for i in range(1,11):
  if i == 3:
    continue
  print(i)
  if i == 6:
    break

# While continue skips a sequence, break breaks out after a sequence ( Line 3 - 8 ).

# Positioning matter: if continue was after the print statement, nothing would change ( Line 4 - 6 ).
