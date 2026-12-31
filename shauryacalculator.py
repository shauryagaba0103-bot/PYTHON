while True:
    print("Welcome to Shaurya's Calculator")
    print("__________________________________")
    print("|________________________________|")
    print("%         CE          C          X")
    print("1/x       x**2        sqr.x      /")
    print("7          8          9          *")
    print("4          5          6          -")
    print("1          2          3          +")
    print("+/-        0          //       mod")
    print("__________________________________")
    a = float(input("Enter the first number"))
    b = input("Enter the symbol")
    c = float(input("Enter the second number if applicable"))
    if b == "sqr.x":
        print(a**0.5)
    elif b == "1/x":
        print(1/a)
    elif b == "%":
            print(a/100)
    elif b == "x**2":
                print(a**2)
    elif b == "X" or b == "C" or b == "CE":
         print("Please run the program again")
    elif b == "/":
         print(a/c)
    elif b == "-":
         print(a-c)
    elif b == "+":
         print(a+c)
    elif b == "mod":
         print(a%c)
    elif b == "//":
         print(a//c)
    elif b == "+/-":
         print(-a)
    else:
         print("ERROR")