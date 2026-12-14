# Demonstrating OverflowError

try:
    result = 10.0 ** 10000
    print("Result:", result)

except OverflowError:
    print("Error: The calculation exceeded the floating-point range.")
