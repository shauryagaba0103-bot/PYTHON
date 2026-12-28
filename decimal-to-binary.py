a = int(input("ENTER A DECIMAL NUMBER"))
bn = ""
while (a !=0):
    bn = str(a%2) + bn
    a = a //2
print(bn)


#a = int(input("ENTER A DECIMAL NUMBER"))
#b= bin(a)[2:]
#print(b)