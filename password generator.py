import random
import string

length = int(input("Enter the password length: "))

print("Select the characters you want in the password")
print("1. Numbers")
print("2. Letters")
print("3. Special characters")
print("4. Done")

characters = ""

while True:
    option = input("Choose option: ")

    if option == "1":
        characters += string.digits
    elif option == "2":
        characters += string.ascii_letters
    elif option == "3":
        characters += string.punctuation
    elif option == "4":
        break
    else:
        print("Invalid option")

if characters == "":
    print("No characters selected")
else:
    password = ""
    for i in range(length):
        password += random.choice(characters)

    print("Your password is:", password)