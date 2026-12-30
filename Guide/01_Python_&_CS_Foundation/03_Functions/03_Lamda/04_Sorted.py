# 04. Sorted 

animals = ["Elephant","Mouse","Cat"]
animals_sorted = sorted(animals, key = lambda change: len(change) )
for i in animals_sorted:
    print(i)

# The sorted function sorts values alphabetically or from the lowest to biggest number.

# With key = lambda you can change lists ( Line 4 ).