def price_with_gst(price: float, rate: float) -> float:
    if price < 0 or rate < 0:
        raise ValueError("Negative values not allowed")
    return round(price * (1 + rate), 2)