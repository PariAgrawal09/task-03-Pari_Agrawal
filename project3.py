import random
import string
from datetime import datetime

# =====================================
# Random Password Generator
# Developed by Ronak Agrawal
# =====================================

def generate_password(length, use_special=True):
    letters = string.ascii_letters
    digits = string.digits
    special = "!@#$%^&*?"

    characters = letters + digits

    if use_special:
        characters += special

    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits)
    ]

    if use_special:
        password.append(random.choice(special))

    password += random.choices(characters, k=length - len(password))

    random.shuffle(password)

    return "".join(password)


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*?" for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def save_password(password):
    with open("saved_passwords.txt", "a") as file:
        file.write(
            f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')} | {password}\n"
        )


def main():
    print("=" * 50)
    print("      SECURE PASSWORD GENERATOR")
    print("=" * 50)

    while True:
        try:
            length = int(input("\nEnter Password Length (Minimum 6): "))

            if length < 6:
                print("Password length must be at least 6.")
                continue

            special_choice = input(
                "Include Special Characters? (y/n): "
            ).lower()

            use_special = special_choice == "y"

            password = generate_password(length, use_special)

            print("\nGenerated Password:")
            print("-" * 50)
            print(password)
            print("-" * 50)

            print(f"Strength: {check_strength(password)}")

            save = input(
                "\nDo you want to save this password? (y/n): "
            ).lower()

            if save == "y":
                save_password(password)
                print("Password saved successfully!")

            again = input(
                "\nGenerate another password? (y/n): "
            ).lower()

            if again != "y":
                print("\nThank you for using Password Generator!")
                break

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()