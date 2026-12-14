# Demonstrating ValueError

try:
    age = int("twenty")
    print("Age:", age)

except ValueError:
    print("Error: The value cannot be converted into an integer.")
