import pytest
from src import models   

def test_valid_product_and_repr():
    product = models.Product(1, "  Test_1 Product  ", 2343.2, 32)
    
    assert product.id == 1
    assert product.name == "Test_1 Product"
    assert product.price == 2343.2
    assert product.stock == 32
    assert repr(product) == f"(id={product.id}) Name: {product.name}, Quantity = {product.stock}, Price = {product.price}"
    
@pytest.mark.parametrize(
    ("id", "name", "price", "stock", "error_type"),
    [
        ("21", "Test", 231.4, 23, TypeError), # ID_CHECK: Product id must be an integer
        (True, "Test", 231.4, 23, TypeError), # ID_CHECK: Product id must be an integer
        (0, "Test", 231.4, 23, ValueError), # ID_CHECK: Product id must be positive
        (-5, "Test", 231.4, 23, ValueError), # ID_CHECK: Product id must be positive
        (1_000_000, "Test", 231.4, 23, ValueError), # ID_CHECK: Id values only upto a million are allowed
        (1, 321, 231.4, 23, TypeError), # PRODUCT_CHECK: Product name must be a string
        (1, "x" * 21, 231.4, 23, ValueError), # PRODUCT_CHECK: Product name should be from 1 to 20 characters
        (1, "   ", 231.4, 23, ValueError), # PRODUCT_CHECK: Product name should be from 1 to 20 characters
        (1, "Test", 231.4, True, TypeError), # STOCK_CHECK: Stock amount must be an integer
        (1, "Test", 231.4, "23", TypeError), # STOCK_CHECK: Stock amount must be an integer
        (1, "Test", 231.4, -5, ValueError), # STOCK_CHECK: Stock amount must be positive or zero
        (1, "Test", True, 23, TypeError), # PRICE_CHECK: Price must be a number (integer or float)
        (1, "Test", "231.4", 23, TypeError), # PRICE_CHECK: Price must be a number (integer or float)
        (1, "Test", 0, 23, ValueError), # PRICE_CHECK: Price must be positive
        (1, "Test", -231.4, 23, ValueError) # PRICE_CHECK: Price must be positive
    ]
)
def test_invalid_id_rejection(id, name, price, stock, error_type):
    with pytest.raises(error_type):
        models.Product(id, name, price, stock)