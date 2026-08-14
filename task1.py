# password generator

import random
import string

print("----- Password Generator -----")

length = int(input("Enter password length: "))

# Characters
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
special = "!@#$%^&*"

# Include all character types
password = [
    random.choice(uppercase),
    random.choice(lowercase),
    random.choice(numbers),
    random.choice(special)
]

# Add remaining characters
all_characters = uppercase + lowercase + numbers + special

for i in range(length - 4):
    password.append(random.choice(all_characters))

# Shuffle password
random.shuffle(password)

password = "".join(password)

print("Generated Password:\n", password)