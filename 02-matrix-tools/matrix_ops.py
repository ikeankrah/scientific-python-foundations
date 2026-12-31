import numpy as np

#----- Pure Python versions -----
# The matrix_add is a function with two parameters namely 'A' and 'B'.
def matrix_add(A,B):
    # This is an if conditional statement that is True when the length of the values
    # in A is not equal to the length of the values B or if the length of the contents
    # in the first row or first list of A is not equal to that of B.
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        # If the condition is True, this code raises the ValueError and prints the string
        # inside the bracket so that the code does not crash and continues to run.
        raise ValueError("Matrices must have the same size")
    # These variables are only known to the matrix_add function and is not defined outside
    # the function, the rows stores the number of characters in A and B and allows you to
    # assess A[i] and B[i] (looping over the characters) during for looping, cols stores
    # the number of characters in each rows of A and B and allows you to assess A[][j] and
    # B[][j] during the for looping.
    # result stores the final answer we get after the mother for loop. It is directly
    # on top of the mother loop and is appended inside the mother's loop.
    rows = len(A)
    cols = len(B[0])
    result = []
    # This code allows you to loop through the assessed A[i] and B[i].
    for i in range(rows):
        # new_row stores the final answer we get after the daughter for loop. It should be directly
        # on top of the daughter loop and is appended inside the daughter's loop.
        new_row = []
        # This code allows you to loop through the assessed A[][j] and B[][j] and because
        # it is inside the "rows" loop, it can assess A[i][j] and B[i][j].
        for j in range(cols):
            new_row.append(A[i][j] + B[i][j])
        result.append(new_row)
    return result


# The matrix_transpose is a function with one parameter namely 'A'.
def matrix_transpose(A):
    # These variables are only known to the matrix_transpose function and is not defined outside
    # the function, the rows stores the number of characters in A and allows you to
    # assess A[i] (looping over the characters) during for looping, cols stores
    # the number of characters in each rows of A and allows you to assess A[][j] and
    # during the for looping.
    # result stores the final answer we get after the mother for loop. It is directly
    # on top of the mother loop and is appended inside the mother's loop.
    rows = len(A)
    cols = len(A[0])
    result = []
    # This code allows you to loop through the assessed A[][j]
    for j in range(cols):
        # new_row stores the final answer we get after the daughter for loop. It should be directly
        # on top of the daughter loop and is appended inside the daughter's loop.
        new_row = []
        # This code allows you to loop through the assessed A[i][] and becuase
        # it is inside the "j" loop, it can assess A[i][j].
        for i in range(rows):
            new_row.append(A[i][j])
        result.append(new_row)
    return result


# The matrix_multiply is a function with two parameters namely 'A' and 'B'.
def matrix_multiply (A, B):
    # This is an if conditional statement that is True when the length of the characters
    # in the rows of A is not equal to the length of the values B
    if len(A[0]) != len(B):
        # If the condition is True, this code raises the ValueError and prints the string
        # inside the bracket so that the code does not crash and continues to run.
        raise ValueError("Columns of A and rows of B not equal")
    # These variables are only known to the matrix_multiply function and is not defined outside
    # the function, the 'm' stores the number of characters in A (len(A)), but not B since the number
    # of characters in A is not always equal to the number of characters in B (e.g when A and
    # B are non-square matrices) and allows you to assess A[i] (looping over the characters)
    # during the for looping, 'n' stores the number of characters in B (len(B)) and number of
    # characters in the rows of A (len(A[0])) since they are/ must be equal and allows you to
    # assess B[i] and A[][j] during the for looping, because they are the same we must redefine it
    # as not 'i' or 'j' because they are not but as A[][k] and B[k]
    # 'p' stores the number of characters in each rows of B (len(B[0])) and allows you to assess
    # B[][j] during the for looping.
    # result stores the final answer we get after the mother for loop. It is directly
    # on top of the mother loop and is appended inside the mother's loop.
    m = len(A)
    n = len(B)
    p = len(B[0])
    result = []
    # This code allows you to loop through the assessed A[i]
    for i in range(m):
        # new_row stores the final answer we get after the daughter for loop. It should be directly
        # on top of the daughter loop and is appended inside the daughter's loop.
        new_row = []
        # This code allows you to loop through the assessed and B[][j] and becuase
        # it is inside the "m" loop, it can assess A[i] and B[][j].
        for j in range(p):
            # total stores the final answer we get after the granddaughter for loop. It should be directly
            # on top of the granddaughter loop and is modified inside the granddaughter's loop.
            total = 0
            # This code allows you to loop through the assessed A[][k] and B[k][] and becuase
            # it is inside the "m" and "p" loop, it can assess A[i][k] and B[i][j].
            for k in range(n):
                total = total + A[i][k] * B[k][j]
            new_row.append(total)
        result.append(new_row)
    return result


# ----- Numpy versions -----
def np_matrix_add(A, B):
    return np.array(A) + np.array(B)
def np_matrix_transpose(A):
    return np.transpose(A)
def np_matrix_multiply (A, B):
    return np.array(A) @ np.array(B)


# ----- Comparison helper -----
# The results_match is a function with two parameters namely 'py_result' and 'np_result'.
def results_match(py_result, np_result):
    # Returns True if results from Pure Python versions has the same matrix shape as the
    # results from Numpy versions
    return (np.shape(py_result) == np.shape(np_result)
            # Returns True if each value in the resulting matrix from Pure Python versions
            # and that from Numpy versions is equal
            and np.allclose(py_result, np_result))


# ----- Tests -----
def run_tests():
    # these assert works like this:
    # If assert True, move on and don't print the string
    # If assert False, it raises an AssertionError, stops execution of the code and prints the string
    # # If assert False, and there are no strings after, then it raises an AssertionError,
    # stops execution of the code only.
    # In this case, the True and False are replaced with a comparison that gives a boolean answer.
    assert matrix_add([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[6, 8], [10, 12]]
    assert matrix_add([[1, 2, 4], [3, 4, 1], [1, 9, 3]], [[1, 5, 2], [1, 4, 1], [1, 4, 3]]) == [[2, 7, 6], [4, 8, 2], [2, 13, 6]]
    assert matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    assert matrix_multiply([[8, 2, 1], [1, 2, 0]], [[2, 1], [3, 2], [1, 9]]) == [[23, 21], [8, 5]]
    assert matrix_transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert matrix_transpose([[2, 1], [4, 5]]) == [[2, 4], [1, 5]]

    assert np.array_equal(np_matrix_add([[1, 1], [2, 5], [1, 3]], [[6, 2], [1, 1], [0, 4]]),
                          [[7, 3], [3, 6], [1, 7]]), "np_matrix_add failed"
    assert np.array_equal(np_matrix_multiply([[1, 2], [3, 4], [1, 4]], [[3, 2, 1], [5, 4, 0]]),
                          [[13, 10, 1], [29, 22, 3], [23, 18, 1]]), "np_matrix_multiply failed"
    assert np.allclose(np_matrix_multiply([[6.5, 2, 5.2], [3, 5, 1]], [[1, 1], [2.0, 5], [1.2, 3]]),
                       [[16.74, 32.1], [14.2, 31]]), "decimal multiply failed"
    assert np.array_equal(np_matrix_transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
    C = [[2, 1, 3], [5, 2, 8]]
    assert matrix_transpose (matrix_transpose(C)) == C, "double transpose failed"
    # Two things are in work here, the error check and assertion test.
    # If an error is raised under the try, code execution jumps straight to except ValueError: -> pass
    # test passes the next test runs.
    # But if no ValueError is raised as a result of ValueError bug, code execution reaches assert False
    # then because assert is at False, the string is printed.
    try:
        matrix_add([[1, 2], [3, 4]], [[1, 2, 3], [4, 5, 6]])
        assert False, "should have raised a ValueError"
    except ValueError:
        pass
    print("All tests passed")

# This means only run your test suite (run_test()) when you execute matrix_ops.py directly,
# and not when another file imports it.
# Importing the file gives you access to every function in this file except run_tests().
if __name__ == "__main__":
    run_tests()
