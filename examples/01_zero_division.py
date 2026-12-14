# Demonstrating ZeroDivisionError

try:
    numerator = 10
    denominator = 0
    result = numerator / denominator
    print("Result:", result)

except ZeroDivisionError:
    print("Error: You cannot divide a number by zero.")
