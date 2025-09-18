import random
import string

def generate_password(length=12, include_symbols=True):
    letters_digits = string.ascii_letters + string.digits
    symbols = string.punctuation if include_symbols else ""
    all_chars = letters_digits + symbols

    if len(all_chars) == 0:
        raise ValueError("No character sets selected!")

    return ''.join(random.choice(all_chars) for _ in range(length))

def main():
    print("=== CODSOFT Password Generator ===")
    try:
        length = int(input("Enter desired password length (min 4): "))
        if length < 4:
            print("Password length must be at least 4.")
            return

        include_symbols = input("Include symbols? (y/n): ").strip().lower() == 'y'
        password = generate_password(length, include_symbols)
        print("Generated Secure Password:", password)
    except ValueError:
        print("Please enter a valid number for length.")

if __name__ == "__main__":
    main()
