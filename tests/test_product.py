import pytest
from src.models import Product


@pytest.fixture
def product() -> Product:
    return Product(999999, "  Test1_Product  ", 2343.2, 32)


def test_valid_product_and_repr(product):
    assert product.id == 999999
    assert product.name == "Test1_Product"
    assert product.price == 2343.2
    assert product.stock == 32
    assert repr(
        product) == f"(id={product.id}) Name: {product.name}, Quantity = {product.stock}, Price = {product.price}"


def test_id_overriding(product):
    with pytest.raises(AttributeError):
        product.id = 1


@pytest.mark.parametrize(
    ("id", "name", "price", "stock", "error_type"),
    [
        # ID_CHECK: Product id must be an integer
        ("21", "Test", 231.4, 23, TypeError),
        # ID_CHECK: Product id must be an integer
        (True, "Test", 231.4, 23, TypeError),
        # ID_CHECK: Product id must be positive
        (0, "Test", 231.4, 23, ValueError),
        # ID_CHECK: Product id must be positive
        (-5, "Test", 231.4, 23, ValueError),
        # ID_CHECK: Id values only upto a million are allowed
        (1_000_000, "Test", 231.4, 23, ValueError),
        # PRODUCT_CHECK: Product name must be a string
        (1, 321, 231.4, 23, TypeError),
        # PRODUCT_CHECK: Product name should be from 1 to 20 characters
        (1, "x" * 21, 231.4, 23, ValueError),
        # PRODUCT_CHECK: Product name should be from 1 to 20 characters
        (1, "   ", 231.4, 23, ValueError),
        # STOCK_CHECK: Stock amount must be an integer
        (1, "Test", 231.4, True, TypeError),
        # STOCK_CHECK: Stock amount must be an integer
        (1, "Test", 231.4, "23", TypeError),
        # STOCK_CHECK: Stock amount must be positive or zero
        (1, "Test", 231.4, -5, ValueError),
        # PRICE_CHECK: Price must be a number (integer or float)
        (1, "Test", True, 23, TypeError),
        # PRICE_CHECK: Price must be a number (integer or float)
        (1, "Test", "231.4", 23, TypeError),
        (1, "Test", 0, 23, ValueError),  # PRICE_CHECK: Price must be positive
        # PRICE_CHECK: Price must be positive
        (1, "Test", -231.4, 23, ValueError)
    ]
)
def test_invalid_product_creation(id, name, price, stock, error_type):
    with pytest.raises(error_type):
        Product(id, name, price, stock)


def test_valid_add_stock(product):
    product.add_stock(1)
    assert product.stock == 33

    product.add_stock(99)
    assert product.stock == 132


@pytest.mark.parametrize(
    ("quantity_to_add", "error"),
    [
        (True, TypeError),
        ("12", TypeError),
        (-2, ValueError),
        (0, ValueError),
    ]
)
def test_invalid_add_stock(product, quantity_to_add, error):
    with pytest.raises(error):
        product.add_stock(quantity_to_add)


def test_valid_remove_stock(product):
    product.remove_stock(1)
    assert product.stock == 31

    product.remove_stock(20)
    assert product.stock == 11


@pytest.mark.parametrize(
    ("quantity_to_remove", "error"),
    [
        (True, TypeError),
        ("12", TypeError),
        (-2, ValueError),
        (0, ValueError),
        (33, ValueError),
    ]
)
def test_invalid_remove_stock(product, quantity_to_remove, error):
    with pytest.raises(error):
        product.remove_stock(quantity_to_remove)
