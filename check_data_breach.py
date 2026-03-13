import time

breached_passwords = [
    "123456",
    "password",
    "qwerty",
    "abc123",
    "letmein",
    "welcome",
    "admin"
]

print("DATA BREACH PASSWORD CHECKER")
print("----------------------------")

password = input("\nEnter your password to check: ")

print("\nChecking breach database...")
time.sleep(2)

if password in breached_passwords:

    print("\n⚠️ WARNING")
    print("This password appears in known data breaches")
    print("Status: UNSAFE")

else:

    print("\nStatus: SAFE")
    print("No known breaches detected")