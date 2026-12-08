import secrets
import string

def generate_password(length=16):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(alphabet) for _ in range(length))

if __name__ == "__main__":
    try:
        user_len = int(input("Enter password length (default 16): ") or 16)
        print("Generated Password:", generate_password(max(4, user_len)))
    except ValueError:
        print("Invalid input. Using default length 16:", generate_password())
