# 01. Scope

x = "Global"
len = 10

def enclosing():
    x = "Enclosing"
    def local():
        y = 10
        print(x)
        print(y)

    local()

# print(x) 

# enclosing()

# print(len("Hello"))





# Scope descirbes where variables are visible und useable.

# Follows the LEGB rule, shows how the compiler proves a variable.

# 01. L = Local, variables in functions or inner functions ( Line 9 ).

# 02. E = Enclosing, variables in outer functions ( Line 7 ).

# 03. G = Global, variables in the global ( Line 3 ).

# 04. B = Built-ins, variables as built-in function ( Line 4 ).