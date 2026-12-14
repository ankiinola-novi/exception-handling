# Demonstrating IndexError

try:
    fruits = ["Apple", "Mango", "Banana"]
    print(fruits[5])

except IndexError:
    print("Error: The requested list index does not exist.")
