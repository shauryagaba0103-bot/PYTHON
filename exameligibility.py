a = input("DO YOU HAVE YOUR SCHOOL ADMIT CARD, yes or no?")
if a == "no":
    print("ACCESS DENIED")
else:
    d = int(input("ENTER YOUR ATTENDANCE"))
    if d > 75:
        print("ACCESS GRANTED")