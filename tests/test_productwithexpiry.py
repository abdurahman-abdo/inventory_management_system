import pytest
from datetime import date, datetime, timedelta
from src import models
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
    assert repr(
        product) == f"(id={product.id}) Name: {product.name}, Quantity = {product.stock}, Price = {product.price}, Expiry date = {product.exp_date}"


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
        (date.today() - timedelta(days=3), True),
        (date.today(), True),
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


@pytest.mark.parametrize(
    ("today_val", "exp_date", "exp_status"),
    [
        (date(2025, 11, 27), date(2026, 12, 20), False),
        (date(2025, 11, 27), date(2024, 12, 20), True),
        (date(2026, 12, 20), date(2026, 12, 20), True),
        (date(2023, 12, 20), date(2026, 12, 20), False),
    ],
)
def test_dynamic_date(monkeypatch, product, today_val, exp_date, exp_status):
    class FakeDate(date):
        @classmethod
        def today(cls):
            return today_val

    product.exp_date = exp_date
    monkeypatch.setattr(models, "date", FakeDate)
    assert product.is_expired() is exp_status
