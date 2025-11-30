import random
import string

print("------ Password Generator ------")

# Asking user for length
try:
    length = int(input("Enter password length (Example: 8, 10, 12): "))
except:
    print("Invalid input! Please enter numbers only.")
    exit()

# Asking choices
use_lower = input("Include lowercase letters? (y/n): ").lower() == "y"
use_upper = input("Include uppercase letters? (y/n): ").lower() == "y"
use_numbers = input("Include numbers? (y/n): ").lower() == "y"
use_symbols = input("Include symbols? (y/n): ").lower() == "y"

# Creating a pool based on choices
characters = ""

if use_lower:
    characters += string.ascii_lowercase

if use_upper:
    characters += string.ascii_uppercase

if use_numbers:
    characters += string.digits

if use_symbols:
    characters += "!@#$%&*?-_"

# If nothing selected
if characters == "":
    print("You didn't select any character type. Please run again.")
    exit()

# Function to generate password
def generate_pass():
    pwd = ""
    for _ in range(length):
        pwd += random.choice(characters)
    return pwd

# First generated password
password = generate_pass()

# Loop for multiple generation
while True:
    print("\nGenerated Password:", password)

    again = input("\nGenerate another password with SAME settings? (y/n): ").lower()

    if again == "y":
        password = generate_pass()
    else:
        print("\nThank you for using Password Generator :)")
        break