# Demonstrating invalid user input
# "InputError" is not a built-in Python exception.
# Converting non-numeric input to an integer raises ValueError.

user_input = "hello"

try:
    number = int(user_input)
    print("You entered:", number)

except ValueError:
    print("Invalid input: Please enter a whole number.")
