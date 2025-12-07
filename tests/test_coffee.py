import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_coffee_init():
    coffee = Coffee("Latte")
    assert coffee.name == "Latte"
    assert coffee.orders() == []

def test_coffee_name_validation():
    with pytest.raises(ValueError):
        Coffee("A")
    with pytest.raises(ValueError):
        Coffee("AB")

def test_coffee_orders():
    coffee = Coffee("Latte")
    customer = Customer("Alice")
    order1 = Order(customer, coffee, 5.0)
    order2 = Order(customer, coffee, 6.0)
    orders = coffee.orders()
    assert len(orders) == 2
    assert order1 in orders
    assert order2 in orders

def test_coffee_customers():
    coffee = Coffee("Latte")
    customer1 = Customer("Alice")
    customer2 = Customer("Bob")
    Order(customer1, coffee, 5.0)
    Order(customer2, coffee, 6.0)
    Order(customer1, coffee, 4.0)
    customers = coffee.customers()
    assert len(customers) == 2
    assert customer1 in customers
    assert customer2 in customers

def test_num_orders():
    coffee = Coffee("Latte")
    customer = Customer("Alice")
    Order(customer, coffee, 5.0)
    Order(customer, coffee, 6.0)
    assert coffee.num_orders() == 2

def test_average_price():
    coffee = Coffee("Latte")
    customer = Customer("Alice")
    Order(customer, coffee, 5.0)
    Order(customer, coffee, 6.0)
    assert coffee.average_price() == 5.5

def test_average_price_no_orders():
    coffee = Coffee("Latte")
    assert coffee.average_price() == 0.0
