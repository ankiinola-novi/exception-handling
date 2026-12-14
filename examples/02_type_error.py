# Demonstrating TypeError

try:
    number = 10
    text = " apples"
    result = number + text
    print(result)

except TypeError:
    print("Error: You cannot add an integer and a string directly.")
