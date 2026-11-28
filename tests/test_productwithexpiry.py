import pytest
from datetime import date, datetime, timedelta
from src.models import ProductWithExpiryDate

@pytest.fixture
def product():
    return ProductWithExpiryDate(1, "Test2_Product", 213, 23, date.fromisoformat("2026-12-31"))

def test_valid_prod_with_expiry(product):
    assert product.id == 1
    assert product.name == "Test2_Product"
    assert product.price == 213
    assert product.stock == 23
    assert product.exp_date == date(2026, 12, 31)
    assert repr(product) ==  f"(id={product.id}) Name: {product.name}, Quantity = {product.stock}, Price = {product.price}, Expiry date = {product.exp_date}"


@pytest.mark.parametrize(
    ("exp_date"),
    [
        "2026-12-31",
        datetime.fromisoformat("2026-12-31")
    ]
)
def test_invalid_date(product, exp_date):
    with pytest.raises(TypeError):
        product.exp_date = exp_date

@pytest.mark.parametrize(
    ("exp_date", "status"),
    [
        (date(202, 11, 12), True),
        (date.today(), True),
        (date.today() + timedelta(days=1), False),
        (date.today() + timedelta(days=1), False),
        (date.today() + timedelta(days=10), False)
    ]
)
def test_is_expired(product, exp_date, status):
    product.exp_date = exp_date
    assert product.is_expired() == status


@pytest.mark.parametrize(
    ("exp_date", "from_expiry"),
    [
        (date.today(), 0),
        (date.today() + timedelta(days=5), 5),
        (date.today() - timedelta(days=3), -3)
    ]
)
def test_time_from_expiry(product, exp_date, from_expiry):
    product.exp_date = exp_date
    assert product.time_from_expiry() == from_expiry