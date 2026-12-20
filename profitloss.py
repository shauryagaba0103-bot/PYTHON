a = int(input("ENTER A COST"))
b = int(input("ENTER THE PRICE SOLD AT"))
if a > b:
    print(a - b,"is the loss incurred")
else:
    print(b - a,"is the profit")