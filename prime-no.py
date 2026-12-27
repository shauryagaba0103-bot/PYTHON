lower = int(input("ENTER A NUMBER"))
count = 0
for i in range(1,lower+1):
    if lower % i == 0:
        count += 1
if count > 2:    
    print(lower,"is not a prime number")
else:
    print(lower,"IS A PRIME NUMBER!!")