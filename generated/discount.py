from typing import Optional

GOLD_DISCOUNT = 0.2
SILVER_DISCOUNT = 0.1
COUPON_FEST50_THRESHOLD = 500.0
COUPON_FEST50_DISCOUNT = 50.0
COUPON_NEW10_DISCOUNT = 0.1
GST_RATE = 0.18


def final_price(price: float, tier: str, coupon: Optional[str] = None) -> float:
    """Calculate the final price after tier discounts, coupons, and GST."""
    if tier == "gold":
        discount_rate = GOLD_DISCOUNT
    elif tier == "silver":
        discount_rate = SILVER_DISCOUNT
    else:
        discount_rate = 0.0

    discounted_price = price - (price * discount_rate)

    if coupon == "FEST50":
        if discounted_price > COUPON_FEST50_THRESHOLD:
            discounted_price -= COUPON_FEST50_DISCOUNT
    elif coupon == "NEW10":
        discounted_price -= discounted_price * COUPON_NEW10_DISCOUNT

    if discounted_price < 0:
        discounted_price = 0.0

    final = discounted_price * (1 + GST_RATE)
    return round(final, 2)

