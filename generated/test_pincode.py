from pincode import is_valid_pincode

def test_valid_pincode():
    assert is_valid_pincode("400001") is True

def test_valid_with_spaces():
    assert is_valid_pincode(" 400001 ") is True

def test_starts_with_zero():
    assert is_valid_pincode("012345") is False

def test_too_short():
    assert is_valid_pincode("12345") is False

def test_too_long():
    assert is_valid_pincode("1234567") is False

def test_contains_letters():
    assert is_valid_pincode("40000a") is False

def test_empty_string():
    assert is_valid_pincode("") is False

def test_none_value():
    assert is_valid_pincode(None) is False

