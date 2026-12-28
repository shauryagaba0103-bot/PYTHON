# 0,1,1,2,3,5,8,13,21,34,55,89,......
sg = int(input("HOW MUCH No.S DO YOU WANT TO PRINT"))
a = 0
b = 1
print(a,end= ",")
print(b,end= ",")
i = 1
while i < sg:
    c = a + b
    a = b
    b = c
    i += 1
    print(c,end= " ,")