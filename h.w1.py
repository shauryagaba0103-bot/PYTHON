a = int(input("ENTER A NUMBER: "))
b = int(input("MULTIPLY THE NUMBER BY HOW MUCH TIMES: "))

for i in range(b):
    ans = a * (i + 1)
    print(a, "X", i + 1, "=", ans)
