import numpy as np

# This function find the unknown of two equations in 2D using the Cramer's rule.
# The function has 6 parameters,this shows the flexibility of parameters in a function,
# it shows that you can use any number of different arguments that you want in the function
# as long as you state it as a parameter of your function.
def solve_2x2(a11, a12, a21, a22, b1, b2):
    """Solve a11*x + a12*y = b1 and a21*x + a22*y = b2."""
    # This code computes the determinant of your matrix.
    det = a11 * a22 - a12 * a21

    # This is an error check code, when th condition is True, it raise a value error
    if abs(det) < 1e-10:
        raise ValueError("Determinant is 0: no unique solution")

    # This code is the formula for Crammer's rule for finding the unknowns in 2D.
    x = (b1 * a22 - b2 * a12) / det
    y = (a11 * b2 - a21 * b1) / det
    return x, y

a = solve_2x2(1, 2, 2, 4, 3, 6)
print(a)

def run_tests():
    # these assert works like this:
    # If assert True, move on and don't print the string
    # If assert False, it raises an AssertionError, stops execution of the code and prints the string
    # In this case, the True and False are replaced with a comparison that gives a boolean answer.
    assert solve_2x2(2, 1, 1, 3, 5, 10) == (1.0, 3.0), "basic case failed"
    assert solve_2x2(3, 2, 1, 4, 12, 14) == (2.0, 3.0), "case 1 failed"
    assert solve_2x2(1, -1, 2, 1, 1, 8) == (3.0, 2.0), "case 2 failed"
    assert np.allclose(solve_2x2(0.1, 0.2, 0.3, 0.7, 3, 2), (170.0, -70.0)), "case 3 failed"
    assert np.allclose(solve_2x2(3, 2, 1, 4, 12, 14), np.linalg.solve([[3, 2], [1, 4]], [12, 14]))
    # Two things are in work here, the error check and assertion test.
    # If an error is raised under the try, code execution jumps straight to except ValueError: -> pass
    # test passes the next test runs.
    # But if no ValueError is raised as a result of ValueError bug, code execution reaches assert False
    # then because assert is at False, the string is printed.
    try:
        solve_2x2(1, 2, 2, 4, 3, 6)
        assert False, "infinitely many case should raise ValueError"
    except ValueError:
        pass
    try:
        solve_2x2(1, 1, 1, 1, 2, 5)
        assert False, "no-solution case should raise ValueError"
    except ValueError:
        pass
    try:
        solve_2x2(0.7, 0.1, 2.1, 0.3, 1, 3)
        assert False, "float-singular case should raise ValueError"
    except ValueError:
        pass

    # decimals: compare with allclose, not ==
    # singular case 1: infinitely many solutions (should raise ValueError)
    # singular case 2: no solution (should raise ValueError)
    print("All tests passed")

# This means only run your test suite (run_test()) when you execute matrix_ops.py directly,
# and not when another file imports it.
# Importing the file gives you access to every function in this file except run_tests().
if __name__ == "__main__":
    run_tests()
