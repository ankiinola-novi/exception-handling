# Demonstrating KeyError

try:
    student = {"name": "Ayesha", "age": 20}
    print(student["grade"])

except KeyError:
    print("Error: The requested key does not exist in the dictionary.")
