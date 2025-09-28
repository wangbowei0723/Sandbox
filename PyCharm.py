MIN_LENGTH = 8  # minimum password length

def main():
    password = get_password(MIN_LENGTH)
    print_asterisks(password)

def get_password(min_length):
    password = input("Enter a password: ")
    while len(password) < min_length:
        print(f"Password must be at least {min_length} characters long.")
        password = input("Enter a password: ")
    return password

def print_asterisks(password):
    print("*" * len(password))

main()
