# Checking Alphabets

# Input from user
char = input("Enter a character: ")

# Check if input is a single character
if len(char) == 1:
    # Check if it is an alphabet using isalpha()
    if char.isalpha():
        print("The character is an alphabet.")
    else:
        print("The character is not an alphabet.")
else:
    print("Please enter only a single character.")
