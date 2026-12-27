while True:
    b = input("")
    for i in range(1,5):
        for j in range(1,11):
            if j == 10:
                print(j, end = " ")
            else:
                print(j, end = " ,")
        print()