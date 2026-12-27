from parking import parking_fee
from parking import is_valid_code

def test_parking_188():
    assert parking_fee(2) == 0
    assert parking_fee(3)  == 1
    assert parking_fee(8) == 5
    assert parking_fee(0) ==0

def test_is_valid():
    assert is_valid_code(8)  is False
    assert is_valid_code(9)  is False
    assert is_valid_code(13)  is False
    assert is_valid_code(14) is True