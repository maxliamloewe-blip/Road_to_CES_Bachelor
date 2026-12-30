# 01. Main Function While Loops

exercise = str(input("Which exercise do you want to do: "))
reps = int(input("How many reps do you want to do of",exercise,":" ))
rep_count = 0
while rep_count < reps:
  rep_count += 1
  print("Rep",rep_count,"finished!")
print("You have finished your",exercise,"workout")

# While loops repeats action, while a condition is True ( Line 6 - 9 ).
