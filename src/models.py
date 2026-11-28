from datetime import date, datetime

class Product:
    def __init__(self, id: int, name: str, price: int | float, stock: int) -> None:
        if not isinstance(id, int) or isinstance(id, bool):
            raise TypeError("Product id must be an integer")
        if id <= 0:
            raise ValueError("Product id must be positive")
        if id >= 1000000:
            raise ValueError("Id values only upto a million are allowed")
        self._id: int = id
        self.name: str = name
        self.stock: int = stock
        self.price: int | float = price
    
    def add_stock(self, qty: int) -> None:
        if not isinstance(qty, int) or isinstance(qty, bool):
            raise TypeError("Quantity to add must be an integer")
        if qty <= 0:
            raise ValueError("Quantity to add must be positive")
        
        self.stock += qty
    
    def remove_stock(self, qty: int) -> None:
        if not isinstance(qty, int) or isinstance(qty, bool):
            raise TypeError("Quantity to remove must be an integer")
        if qty <= 0:
            raise ValueError("Quantity to remove must be positive")
        if (qty > self.stock):
            raise ValueError(f"Can't remove {qty} from {self.name} because it exceeds the available stock ({self.stock})")
        
        self.stock -= qty
    
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def name(self) -> str:
        return self._name
    
    @name.setter
    def name(self, pn: str) -> None:
        if not isinstance(pn, str):
            raise TypeError("Product name must be a string")
        if len(pn.strip()) < 1 or len(pn.strip()) > 20:
            raise ValueError("Product name should be from 1 to 20 characters")
        self._name: str = pn.strip()

    @property
    def stock(self) -> int:
        return self._stock
    
    @stock.setter
    def stock(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Stock amount must be an integer")
        if value < 0:
            raise ValueError("Stock amount must be positive or zero")
        self._stock: int = value
    
    @property
    def price(self) -> int | float:
        return self._price
        
    @price.setter
    def price(self, value: int | float) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Price must be a number (integer or float)")
        if value <= 0:
            raise ValueError("Price must be positive")
        self._price: int | float = value
    
    def __repr__(self) -> str:
        return f"(id={self.id}) Name: {self.name}, Quantity = {self.stock}, Price = {self.price}"

class ProductWithExpiryDate(Product):
    def __init__(self, id: int, name: str, price: int | float, stock: int, exp_date: date) -> None:
        super().__init__(id, name, price, stock)
        self.exp_date: date = exp_date
    
    def is_expired(self) -> bool:
        return date.today() >= self.exp_date

    def time_from_expire(self) -> int:
        """Returns how many days ago it expired in negative form if product already expired"""
        return (self.exp_date - date.today()).days

    @property
    def exp_date(self) -> date:
        return self._exp_date
    
    @exp_date.setter
    def exp_date(self, exp_d: date) -> None:
        if isinstance(exp_d, datetime) or not isinstance(exp_d, date):
            raise TypeError("Expiry date must be a datetime.date value")
        self._exp_date: date = exp_d
    
    def __repr__(self) -> str:
        return f"(id={self.id}) Name: {self.name}, Quantity = {self.stock}, Price = {self.price}, Expiry date = {self.exp_date}"
    
