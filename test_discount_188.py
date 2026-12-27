from parking import members_discount

def test_dicount_members():
    assert members_discount (6) ==0
    assert members_discount(8) ==0
    assert members_discount(0) ==0
    assert members_discount(5) ==0