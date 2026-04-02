import hashlib


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


password = input("Create a password: ")
stored_password = hash_password(password)

print("\nAccount created successfully!\n")


attempts = 3

while attempts > 0:
    login_password = input("Enter your password: ")
    
    if hash_password(login_password) == stored_password:
        print("Login Successful ")
        break
    else:
        attempts -= 1
        print("Wrong password! Attempts left:", attempts)

if attempts == 0:
    print("Account Locked ")