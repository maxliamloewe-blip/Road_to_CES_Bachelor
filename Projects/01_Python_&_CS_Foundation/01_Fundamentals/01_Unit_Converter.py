# 01. Unit Converter - Project 

kilometers = float(input("Enter a number of kilometers: "))
miles = round((kilometers * 0.62),2)
print(f"{kilometers} km are {miles} miles")
print()
celcius = float(input("Enter a number of celcius: "))
fahrenheit = round((celcius * 9 / 5),2)
print(f"{celcius} C° are {fahrenheit} °F")
print()
kg = float(input("Enter a number of kg: "))
pound = round(kg * 2.205,2)
print(f"{kg} kg are {pound} lbs")
