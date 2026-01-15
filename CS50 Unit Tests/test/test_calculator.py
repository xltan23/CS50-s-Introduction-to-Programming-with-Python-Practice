from calculator import get_squared
import pytest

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

def test_float():
    assert get_squared(0.00001) == pytest.approx(0.0000000001)
    assert get_squared(2.5) == 6.25
    assert get_squared(-4.2) == 17.64

def test_error():
    with pytest.raises(TypeError):
        get_squared("2")