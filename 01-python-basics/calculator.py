# This is a basic code for a calculator using a function, for loop and try/except.

# This is a function that perform 4 different maths operations (+, -, * , /)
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
# invalid operator.
# This is a variable called test_cases that contains a list of tuples.
# With each tuple having three characters.
test_cases = [
    (5, 8, "+"),
    (7, 9, "-"),
    (4, 3, "*"),
    (10, 2, "/"),
    (2, 0, "/"),
    (6, 2, "%")
]

# This is a for loop that loops over the contents in a list however, it uses the parameters
# defined in the calculate function to access all the three characters in each tuple looped over.
for a, b, op in test_cases:
    # Every function or code that compute the results we are looking for and is being examine for
    # any error comes under try
    try:
        result = calculate(a, b, op)
        print(f"{a} {op} {b} = {result}")
    # The except defines the error if it is caught, the coder must know the type of error that
    # could be caught among the different types of error. Catching the error allows your code
    # to continue running even if there are syntax errors caught.
    except (ZeroDivisionError, ValueError) as e:
        print(f"Error for ({a}, {b}, '{op}'): {e}")