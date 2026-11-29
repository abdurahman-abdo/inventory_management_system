import pytest
import copy
from datetime import date, timedelta
from src.models import Product, ProductWithExpiryDate
from src.main import Inventory


@pytest.fixture
def product():
    return Product(10, "Test3_Product", 378, 16)


@pytest.fixture
def product_with_expiry():
    return ProductWithExpiryDate(11, "Test4_Product", 569, 65, date.today() + timedelta(weeks=1))


@pytest.fixture
def inventory(product, product_with_expiry):
    inv = Inventory(10)
    inv.add(product)
    inv.add(product_with_expiry)

    return inv


def test_valid_inventory(product, product_with_expiry, inventory):
    assert inventory.products == {10: product, 11: product_with_expiry}
    assert inventory.low_threshold == 10


@pytest.mark.parametrize(
    ("value", "error"),
    [
        (True, TypeError),
        ("12", TypeError),
        (23.4, TypeError),
        (-5, ValueError)
    ]
)
def test_invalid_threshold(value, error):
    with pytest.raises(error):
        Inventory(value)


@pytest.mark.parametrize(
    ("argument", "error"),
    [
        ((10, "Test_Product", 378, 16), TypeError),
        ({10: Product(10, "Test_Product", 378, 16)}, TypeError),
        (Product(10, "Test_Product", 378, 16), ValueError),

    ]
)
def test_invalid_inventory_addition(inventory, argument, error):
    with pytest.raises(error):
        inventory.add(argument)


def test_get_product(product, product_with_expiry, inventory):
    assert inventory.get_product(10) == product
    assert inventory.get_product(11) == product_with_expiry

    with pytest.raises(KeyError):
        inventory.get_product(1)
    with pytest.raises(KeyError):
        inventory.get_product(None)


def test_add_stock(inventory):
    product = inventory.get_product(10)
    product_with_expiry = inventory.get_product(11)

    inventory.add_stock(10, 54)
    inventory.add_stock(11, 5)

    assert product.stock == 70
    assert product_with_expiry.stock == 70


def test_remove_stock(inventory):
    product = inventory.get_product(10)
    product_with_expiry = inventory.get_product(11)

    inventory.remove_stock(10, 6)
    inventory.remove_stock(11, 55)

    assert product.stock == 10
    assert product_with_expiry.stock == 10


@pytest.mark.parametrize(
    ("threshold", "low_stock"),
    [
        (10, 3),
        (20, 5),
        (50, 8),
        (100, 10)
    ]
)
def test_low_stock_products(threshold, low_stock):
    massive_inv = Inventory(threshold)
    i = 50
    stocks = [12, 43, 10, 43, 41, 1, 3, 51, 8, 134, 72]
    for stock in stocks:
        massive_inv.add(
            Product(id=i, name=f"Test{i}_Product", price=20, stock=stock))
        i += 1
    assert len(massive_inv.get_low_stock_products()) == low_stock


def test_expiry_date():
    massive_inv = Inventory(10)
    i = 50
    dates = [
        date.today() - timedelta(days=5),
        date.today() - timedelta(days=1),
        date.today(),
        date.today() + timedelta(days=5),
        date.today() + timedelta(days=3)
    ]
    for d in dates:
        massive_inv.add(ProductWithExpiryDate(
            id=i, name=f"Test{i}_Product", price=20, stock=20, exp_date=d))
        i += 1
    assert len(massive_inv.get_expired_products()) == 3
