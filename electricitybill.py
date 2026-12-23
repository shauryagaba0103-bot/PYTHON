a = float(input("THE NUMBER OF UNITS"))
if a < 50:
    print("Your bill is",a*2.60 + 25)
if a > 50 and a < 100:
    print("Your bill is",a*3.25 + 35)
if a > 100 and a < 200:
    print("Your bill is",a*5.26 + 45)
if a > 200:
    print("Your bill is",a*8.45 +75)