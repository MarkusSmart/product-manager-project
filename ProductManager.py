class ProductManager:

    def __init__(self):
        self.products = []

    def add_product(self, name, price):
        self.products.append({"name": name, "price": price})
        # Calculates discount price based on percentage
def calculateDiscount(self, price, percent):
    return price - (price * percent / 100)
# Calculates the discounted price for a product
