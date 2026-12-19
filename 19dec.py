a = input("Enter a text")
b = a[::-1]
if b == a:
    print(a,"is a palindrome")
else:
    print(a,"is not a palindrome")