# Demonstrating a floating-point underflow condition
# Underflow is not a built-in Python exception.

small_number = 1e-300
result = small_number * small_number

print("Small number:", small_number)
print("After multiplication:", result)

if result == 0.0:
    print("The result underflowed to zero.")
else:
    print("The result is still representable as a floating-point number.")
