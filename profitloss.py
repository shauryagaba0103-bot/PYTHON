a = int(input("ENTER A COST"))
b = int(input("ENTER THE PRICE SOLD AT"))
c = b - a
if a > b:
    print(c,"is the loss incurred")
else:
    print(c,"is the profit")