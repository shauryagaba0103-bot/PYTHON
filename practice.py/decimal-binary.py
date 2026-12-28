a = int(input("ENTER A BINARY NUMBER"))
bn = ""
while (a !=0):
    bn = str(a%2) + bn
    a = a //2
print(bn)
