alphabet_list = ['a', 'b', 'c', 'd','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'] 
user_input = input("Enter a letter: ")

if user_input in alphabet_list:
    print("Yes, user_input is an alphabet")
else:
    print("NO,user_input is not an alphabet")