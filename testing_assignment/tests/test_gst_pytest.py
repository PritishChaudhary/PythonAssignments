import pytest
import os
from src.gst import price_with_gst

#Positive TC
@pytest.mark.parametrize("price, rate, expected", [
    (100,   0.05,  105.0),    #5%  GST
    (100,   0.12,  112.0),    #12% GST
    (100,   0.18,  118.0),    #18% GST
    (100,   0.28,  128.0),    #28% GST
    (0,     0.18,  0.0),      #zero price
    (100,   0.0,   100.0),    #zero rate
    (0,     0.0,   0.0),      #both zero
    (49.99, 0.18,  58.99),    #float price
    (10000, 0.28,  12800.0),  #large amount
])

def test_price_with_gst_positive(price, rate, expected):
    assert price_with_gst(price, rate) == expected

#Negative TC
@pytest.mark.parametrize("price, rate", [
    (-100,  0.18),    # negative price
    (100,  -0.18),    # negative rate
    (-100, -0.18),    # both negative
])

def test_price_with_gst_negative(price, rate):
    with pytest.raises(ValueError):
        price_with_gst(price, rate)

#Edge cases
#result must be rounded to 2 decimal places
def test_result_rounded_to_two_decimals():
    result = price_with_gst(1.005, 0.10)
    assert result == round(result, 2)

#return type must be float
def test_return_type_is_float():
    assert isinstance(price_with_gst(100, 0.18), float)

#Conftest fixture test:

#Check autouse fixture - APP_ENV must be "test"
def test_app_env_is_set():
    assert os.environ.get("APP_ENV") == "test"

# Check fake_user fixture - must return correct dict
def test_fake_user(fake_user):
    assert fake_user["id"] == 1
    assert fake_user["name"] == "TestUser"
