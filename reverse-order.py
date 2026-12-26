while True:
    b = int(input("HOW MUCH DIGITS IS THE NUMBER OF"))
    a = int(input("ENTER A NUMBER"))
    f = ""
    i = 1
    while i <= b:
        f = f+str(a%(10**i)//10**(i-1))
        i += 1
    print(f)