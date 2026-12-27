while True:
    print("|_________________________________|")
    a = int(input("ENTER A NUMBER")) 
    b = int(input("MULTIPLY THE NUMBER BY HOW MUCH TIMES"))
    for i in range(1,b+1): 
        sum = a * i 
        print(a ,"X", i, "=", sum)
    print("|_________________________________|")