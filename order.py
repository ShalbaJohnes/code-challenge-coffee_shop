class Order:
    all = []

    def __init__(self, customer, coffee, price):
        if customer.__class__.__name__ != 'Customer':
            raise ValueError("Customer must be a Customer instance.")
        if coffee.__class__.__name__ != 'Coffee':
            raise ValueError("Coffee must be a Coffee instance.")
        if not isinstance(price, (int, float)) or not (1.0 <= price <= 10.0):
            raise ValueError("Price must be a float between 1.0 and 10.0.")
        self._customer = customer
        self._coffee = coffee
        self._price = price
        customer._orders.append(self)
        coffee._orders.append(self)
        Order.all.append(self)

    @property
    def customer(self):
        return self._customer

    @property
    def coffee(self):
        return self._coffee

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or not (1.0 <= value <= 10.0):
            raise ValueError("Price must be a float between 1.0 and 10.0.")
        self._price = value
