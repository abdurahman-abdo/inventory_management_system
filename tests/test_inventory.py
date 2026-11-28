import pytest
from types import SimpleNamespace
from datetime import date, timedelta
from src.models import Product, ProductWithExpiryDate
from src.main import Inventory

@pytest.fixture
def product():
    return Product(10, "Test3_Product", 378, 16)

@pytest.fixture
def product_with_expiry():
    return ProductWithExpiryDate(11, "Test4_Product", 569, 65, date.today() - timedelta(weeks=1))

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
    ("argument", "error"),
    [
        ((10, "Test3_Product", 378, 16), TypeError),
        ({10: Product(10, "Test3_Product", 378, 16)}, TypeError),
        (Product(10, "Test3_Product", 378, 16), ValueError),
        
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

# to be parametrized
def test_low_stock_products(inventory):
    assert inventory.get_low_stock_products() == []

# to be parametrized
def test_expired_products(inventory):
    assert inventory.get_expired_products() == []
    
# test threshold edge cases