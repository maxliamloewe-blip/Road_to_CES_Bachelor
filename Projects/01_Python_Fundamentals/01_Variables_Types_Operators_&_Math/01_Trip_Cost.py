# 01. Trip Cost Project

print("Trip")
print()

destination = str(input("Destination: "))
transportation = float(input("Transportation cost: "))
rent = float(input("Rent: "))
daily_spend = float(input("Daily spend: "))
days = int(input("Days: "))
overall = destination + transportation + rent + daily_spend * days
print()

print(f"Information to your trip to {destination} for {days)")
print()
print(f"Transportation cost: {transportation}")
print(f"Rent: {rent}")
print(f"Daily spend: {daily_spend}")
print()
print(f"Overall: {overall}")
