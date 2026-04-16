import random
import string

length = int(input("Enter desired password length: "))

print("Select password complexity:")
print("1. Only letters")
print("2. Letters + digits")
print("3. Letters + digits + special characters")

choice = input("Enter choice (1/2/3): ")

letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

if choice == '1':
    characters = letters

elif choice == '2':
    characters = letters + digits

elif choice == '3':
    characters = letters + digits + symbols

else:
    print("Invalid choice! Using default (letters only).")
    characters = letters


password = ""
for i in range(length):
    password += random.choice(characters)


print("\nGenerated Password:", password)
print("Password generated successfully!")