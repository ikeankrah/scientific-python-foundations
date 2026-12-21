# This is a basic code for a calculator using a function, for loop and try/except.
# This is a function that perform 4 different maths operations
# with parameter "a" representing the first argument, "b"
# the second and "op" the third argument or operation in a str form.

def calculate(a,b, op):
    # When a condition is True, the function performs the maths operation
    # and return the result to the line that called it.
    # If none of the conditions is True, the code prints
    # None on the console.
    if op == "+":
        return a+b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b
    elif op == "/":
        return a/b
    else:
            return None


# Test cases covering +, -, *, /, division by zero, and an
# invalid operator
test_cases = [
    (5, 8, "+"),
    (7, 9, "-"),
    (4, 3, "*"),
    (10, 2, "/"),
    (2, 0, "/"),
    (6, 2, "%")
]

for a, b, op in test_cases:
    try:
        result = calculate(a, b, op)
        print(f"{a} {op} {b} = {result}")
    except (ZeroDivisionError, ValueError) as e:
        print(f"Error for ({a}, {b}, '{op}'): {e}")