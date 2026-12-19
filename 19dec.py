a = input("Enter a text")
c = a[-5]
print(c)
b = a[::-1]
if b == a:
    print(a,"is a palindrome")
else:
    print(a,"is not a palindrome")
