from discount import final_price


def test_gold_tier():
    assert final_price(1000.0, "gold") == 944.0


def test_silver_with_fest50():
    assert final_price(1000.0, "silver", "FEST50") == 1003.0


def test_none_tier_with_fest50_low():
    assert final_price(400.0, "none", "FEST50") == 472.0


def test_none_tier_with_new10():
    assert final_price(1000.0, "none", "NEW10") == 1062.0


def test_zero_price_gold():
    assert final_price(0.0, "gold") == 0.0


def test_none_tier_no_coupon():
    assert final_price(100.0, "none") == 118.0


def test_fest50_threshold_not_met():
    assert final_price(400.0, "silver", "FEST50") == 424.8


def test_negative_price_clamping():
    assert final_price(-100.0, "none") == 0.0

