# 02. Tip Cost - Project 

print("We would like to pay")
print("Sure. Your total is 100$")
cost = 100
tip_percentage = float(input("Please choose the tip percentage: "))
print(f"Your total is {cost + (tip_percentage/100 * cost)}")
