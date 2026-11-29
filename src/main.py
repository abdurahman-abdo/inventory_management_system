from src import models


class Inventory:
    def __init__(self, threshold: int) -> None:
        self._products: dict[int, models.Product] = {}
        self.low_threshold: int = threshold

    def add(self, product: models.Product) -> None:
        if not isinstance(product, models.Product):
            raise TypeError("Inventory only accepts Product instances")
        if product.id in self._products:
            raise ValueError(
                f"Product id {product.id} already exists in inventory")
        self._products[product.id] = product

    def get_product(self, pid: int) -> models.Product:
        if (return_val := self._products.get(pid, None)) is None:
            raise KeyError(f"Product id {pid} doesn't exist in the inventory")
        return return_val

    def add_stock(self, pid: int, qty: int) -> None:
        product: models.Product = self.get_product(pid)
        product.add_stock(qty)

    def remove_stock(self, pid: int, qty: int) -> None:
        product: models.Product = self.get_product(pid)
        product.remove_stock(qty)

    def get_low_stock_products(self) -> list[models.Product]:
        return [product for product in self._products.values() if product.stock < self.low_threshold]

    def get_expired_products(self) -> list[models.ProductWithExpiryDate]:
        return [product for product in self._products.values() if isinstance(product, models.ProductWithExpiryDate) and product.is_expired()]

    def generate_report(self) -> str:
        return_val = [
            str(self),
            "|| List of all products                                                                           ||",
            "-" * 100,
        ]
        for prod in self._products.values():
            return_val.append(
                f"|| ({prod.id:0>7}) Name: {prod.name:<20}| Quantity = {prod.stock:<6}| Price = {prod.price:<9.2f}| Status = {"LOW STOCK" if prod.stock < self.low_threshold else " IN STOCK"} ||")
        if len(self._products) == 0:
            return_val.append(
                "|| No product entries                                                                             ||")
        return_val.extend(["="*100, ""],)
        return "\n".join(return_val)

    @property
    def products(self) -> dict[int, models.Product]:
        return self._products.copy()

    @property
    def low_threshold(self) -> int:
        return self._low_threshold

    @low_threshold.setter
    def low_threshold(self, value: int) -> None:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Lowest threshold value must be an integer")
        if value < 0:
            raise ValueError("Lowest threshold value must be positive or zero")
        self._low_threshold = value

    def __str__(self) -> str:
        return "\n".join(["",
                          "=" * 100,
                          "||                                        INVENTORY SUMMARY                                       ||",
                          "=" * 100,
                          f"|| Total products:            {len(self._products):<68}||",
                          f"|| Total units:               {sum(prod.stock for prod in self._products.values()):<68}||",
                          f"|| Products below threshold:  {len(self.get_low_stock_products()):<68}||",
                          "=" * 100
                          ])
