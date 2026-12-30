# 02. map()

numbers = [5,15,25]
new_numbers = list(map(lambda x : x + 5 ,numbers))
for i in new_numbers:
    print(i)

# The map() function allows you to change every value in a list, tuple or set ( Line 3 & 4 ).