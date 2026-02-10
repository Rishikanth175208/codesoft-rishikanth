import random
import string

def generate_password():
    print("--- PASSWORD GENERATOR ---")
    try:
        length = int(input("Enter the desired length of the password: "))
        if length < 4:
            print("For better security, please choose a length of at least 4.")
            return
        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        print(f"\nYour generated password is: {password}")
    except ValueError:
        print("Error: Please enter a valid whole number for the length.")
if __name__ == "__main__":
    generate_password()