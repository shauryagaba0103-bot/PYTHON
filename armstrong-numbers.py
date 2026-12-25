while True:
    p = int(input("ENTER THE NO. OF DIGITS"))
    a = input("ENTER THE NUMBER")
    sum = 0 
    for i in a:
        sum = sum + int(i)**p
        if sum == int(a):
            print(a,"is an armstrong no.")
        else:
            print(a,"is not a armstrong no.")