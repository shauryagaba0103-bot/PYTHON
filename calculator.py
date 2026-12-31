def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    return a / b 
a = float(input("ENTER A FIRST NUMBER"))
b = float(input("ENTER A SECOND NUMBER"))
c = input("WHAT OPERATION DO YOU WANT TO PERFORM (ADD , SUBTRACT , MULTIPLY , DIVIDE )")
if c == "ADD":
    print(add(a, b))
elif c == "SUBTRACT":
    print(subtract(a , b))
elif c == "MULTIPLY":
    print(multiply(a , b))
elif c == "DIVIDE":
    print(divide(a , b))