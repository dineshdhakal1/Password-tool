import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    return password

def check_strength(password):
    if len(password) < 6:
        return "Weak ❌"
    elif len(password) < 10:
        return "Medium ⚠"
    else:
        return "Strong ✅"

while True:
    print("\n1. Generate Password\n2. Check Strength\n3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        length = int(input("Enter password length: "))
        pwd = generate_password(length)
        print("🔐 Password:", pwd)

    elif choice == "2":
        pwd = input("Enter password to check: ")
        print("Strength:", check_strength(pwd))

    elif choice == "3":
        break

    else:
        print("Invalid choice")
