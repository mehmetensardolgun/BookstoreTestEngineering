"""DEMONSTRATION ONLY -- intentionally unstable tests (not part of tests/).

Two classic causes of flakiness:
  1. order dependence: the tests share one module-level store, so the result
     depends on which test runs first;
  2. uncontrolled randomness: the quantity is drawn at random and is sometimes
     larger than the stock.
"""
import random

from bookstore.orders import Bookstore

SHOP = Bookstore({"A": 5})            # shared mutable state across tests


def test_stock_is_full_at_start():
    assert SHOP.stock["A"] == 5       # only true if no order was placed yet


def test_place_an_order():
    SHOP.place("O1", "A", 2, 1000)    # also fails when it runs second: duplicate ID
    assert SHOP.stock["A"] == 3


def test_random_quantity_can_be_ordered():
    shop = Bookstore({"A": 5})
    quantity = random.randint(1, 10)  # 6..10 exceed the stock of 5
    shop.place("R1", "A", quantity, 1000)
    assert shop.stock["A"] == 5 - quantity
