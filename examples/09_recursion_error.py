# Demonstrating RecursionError

def repeat_call():
    return repeat_call()

try:
    repeat_call()

except RecursionError:
    print("Error: Maximum recursion depth was exceeded.")
