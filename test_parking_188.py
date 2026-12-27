from parking import parking_fee

def test_parking_188():
    assert parking_fee(2) == 0
    assert parking_fee(3)  == 1
    