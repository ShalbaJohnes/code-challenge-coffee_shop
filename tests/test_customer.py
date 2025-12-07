import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def test_customer_init():
    customer = Customer("Alice")
    assert customer.name == "Alice"
    assert customer.orders() == []

def test_customer_name_validation():
    with pytest.raises(ValueError):
        Customer("")
    with pytest.raises(ValueError):
        Customer("A" * 16)

def test_customer_create_order():
    customer = Customer("Alice")
    coffee = Coffee("Latte")
    order = customer.create_order(coffee, 5.0)
    assert order.customer == customer
    assert order.coffee == coffee
    assert order.price == 5.0
    assert order in customer.orders()

def test_customer_coffees():
    customer = Customer("Alice")
    coffee1 = Coffee("Latte")
    coffee2 = Coffee("Espresso")
    customer.create_order(coffee1, 5.0)
    customer.create_order(coffee2, 4.0)
    customer.create_order(coffee1, 5.5)
    coffees = customer.coffees()
    assert len(coffees) == 2
    assert coffee1 in coffees
    assert coffee2 in coffees

def test_most_aficionado():
    customer1 = Customer("Alice")
    customer2 = Customer("Bob")
    coffee = Coffee("Latte")
    customer1.create_order(coffee, 5.0)
    customer1.create_order(coffee, 6.0)
    customer2.create_order(coffee, 4.0)
    aficionado = Customer.most_aficionado(coffee)
    assert aficionado == customer1

def test_most_aficionado_no_orders():
    coffee = Coffee("Latte")
    assert Customer.most_aficionado(coffee) is None
