a = input("SELECT A VEHICLE (cycle, car, bike, rikshaw): ")

if a == "cycle":
    b = input("SELECT YOUR CYCLE (tricycle, bicycle): ")
    if b == "tricycle":
        print("YOUR VEHICLE IS A TRICYCLE")
    elif b == "bicycle":
        print("YOUR VEHICLE IS A BICYCLE")

elif a == "car":
    b = input("SELECT YOUR CAR (sedan, xuv): ")
    if b == "sedan":
        print("YOUR VEHICLE IS A SEDAN")
    elif b == "xuv":
        print("YOUR VEHICLE IS A MAHINDRA XUV 700")

elif a == "bike":
    b = input("SELECT YOUR BIKE (motor bike, scooter): ")
    if b == "motor bike":
        print("YOUR VEHICLE IS A MOTOR BIKE")
    elif b == "scooter":
        print("YOUR VEHICLE IS A SCOOTER")

elif a == "rikshaw":
    b = input("SELECT YOUR RIKSHAW (electric rikshaw, rikshaw on petrol): ")
    if b == "electric rikshaw":
        print("YOUR VEHICLE IS AN ELECTRIC RIKSHAW")
    elif b == "rikshaw on petrol":
        print("YOUR VEHICLE IS A RIKSHAW RUNNING ON PETROL")

print(a)
print("LETS GO TO THE MARKET")

c = input("SELECT YOUR SNACK - CHIPS or NAMKEEN or MATTHI or DONUT or CREAM ROLL: ")
if c == "chips":
    print("YOUR SNACK IS CHIPS and ₹10 is the price to pay")
elif c == "namkeen":
    print("YOUR SNACK IS NAMKEEN AND ₹50 is the price to pay")
elif c == "matthi":
    print("YOUR SNACK IS MATTHI AND ₹60 is the price to pay")
elif c == "donut":
    print("YOUR SNACK IS DONUT AND ₹75 is the price to pay")
elif c == "cream roll":
    print("YOUR SNACK IS CREAM ROLL AND ₹100 is the price to pay")