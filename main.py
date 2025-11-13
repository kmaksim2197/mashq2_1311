class Product:
    def __init__(self, name, price, stock):
        self.__name = name
        self.__price = price
        self.__stock = stock

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_stock(self):
        return self.__stock

    def purchase(self, quantity):
        if quantity <= 0:
            return False
        if self.__stock >= quantity:
            self.__stock -= quantity
            return True
        return False

    def is_available(self):
        return self.__stock > 0


class InventoryManager:
    def __init__(self):
        self.__products = {}

    def add_product(self, product):
        self.__products[product.get_name()] = product

    def restock(self, product_name, quantity):
        if product_name in self.__products:
            product = self.__products[product_name]
            product._Product__stock += quantity
            return True
        return False

    def get_product(self, product_name):
        return self.__products.get(product_name)
