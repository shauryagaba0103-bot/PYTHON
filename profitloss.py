a = int(input("ENTER A COST"))
b = int(input("ENTER THE PRICE SOLD AT"))
c = b - a
d = a - b
if a > b:
    print(d,"is the loss incurred")
else:
    print(c,"is the profit")