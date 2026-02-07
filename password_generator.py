import secrets
import string

def generate_password(length):
    if length < 6:
        return "Password length should be at least 6 characters."

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

try:
    length = int(input("Enter password length: "))
    result = generate_password(length)
    print("Generated Password:", result)
except ValueError:
    print("Please enter a valid number.")
