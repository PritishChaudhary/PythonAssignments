from unittest.mock import patch

def get_exchange_rate(pair: str) -> float:
    rates = {"USD/INR": 89.0, "GBP/INR": 105.0}
    return rates.get(pair, 100.0)

def convert(amount: float, pair: str) -> float:
    rate = get_exchange_rate(pair)
    return round(amount * rate, 2)

def test_convert_with_fixed_rate():
    with patch(f"{__name__}.get_exchange_rate", return_value=92.30) as mock_rate:
        result = convert(100, "USD/INR")

        print(f"Mocked rate : {mock_rate.return_value}")
        print(f"Converted   : {result}")
