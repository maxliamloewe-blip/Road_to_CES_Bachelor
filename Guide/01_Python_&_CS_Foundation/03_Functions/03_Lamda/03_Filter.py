# 03. Filter 

number = {1,2,3,4,5,6,7,8,9,10}
even_numbers = set(filter(lambda x : x % 2 == 0,number))
for i in even_numbers:
    print(i)

# The filter() function allows you to filter a list, tuple or set ( Line 4 ).