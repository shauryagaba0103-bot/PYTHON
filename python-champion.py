secret = 45
hearts = 5

for attempt in range(5):
    guess = int(input("ENTER A NUMBER: "))
    hearts = hearts - 1  # Lose 1 heart per guess
    distance = abs(secret - guess)  # How far away the guess is

    if distance == 0:
        print("CORRECT GUESS! ❤ left =", hearts)
        break
    elif distance <= 10:
        print("Hint = HOT! ❤ left =", hearts)
    else:
        print("Hint = COLD! ❤ left =", hearts)
else:
    print("YOU LOST! CORRECT NO. IS", secret)
