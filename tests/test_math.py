# This is a simple function we want to test
def add(a, b):
    return a + b

# pytest automatically finds functions that start with "test_"
# and runs them as tests
def test_add():
    assert add(2, 3) == 5      # assert = "this must be true, or fail"

def test_add_negative():
    assert add(-1, 1) == 0     # testing with negative numbers too