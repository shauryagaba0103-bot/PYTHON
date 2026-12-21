a = float(input("How much is your weight"))
b = float(input("How much is your height"))
c = (a/b*2)
if c < 18.5:
    print("you are underweight")
if c > 18.5 and c < 24.9:
    print("You are healthy")
if c > 25.0 and c < 29.9:
    print("You are overweight")
if c > 30.0 and c < 39.9:
    print("You are obese")
if c >= 40:
    print("You are extreme obese")