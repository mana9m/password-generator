import string
import secrets

def generate_password():
    while True:
        try:
            len_pass = int(input("How long do you want the password to be? (Better to be more than 8) "))
            if len_pass > 0:
                break

        except ValueError:
                print("Please enter a natural number.")


    all_chars_list = string.ascii_letters + string.digits + string.punctuation

    password = "".join(secrets.choice(all_chars_list) for i in range(len_pass))
        
    print("your password:  ", password)

generate_password()