secret = 45
i = 0
while i < 5:
    a = int(input("ENTER A NUMBER")) * 5
    b = secret - a
    c = a - secret
    if b > 10 or c < -10:
        print("hint = hot ", " ❤ left = 4")
    
    elif b > 20 or c < -20:
        print("hint = cold ","❤ left = 3" )
    elif b == 0 or c == 0:
                print("CORRECT GUESS ")
    elif b > 20 or c < -20:
                    print("hint = cold ")
    elif b > 20 or c < -20:
                       print("hint = cold ")