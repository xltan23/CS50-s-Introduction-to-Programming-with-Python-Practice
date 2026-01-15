from calculator import get_squared

def test_positive():
    # try:
    #     get_squared(2) == 4
    # except AssertionError:
    #     print("Test failed for input 2")
    assert get_squared(2) == 4
    assert get_squared(5) == 25

def test_negative():
    assert get_squared(-3) == 9
    assert get_squared(-7) == 49

def test_zero():
    assert get_squared(0) == 0