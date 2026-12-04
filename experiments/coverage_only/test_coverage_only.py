"""A deliberately 'coverage-driven' suite used only in the mutation experiment.

It was written to reach 100% statement and branch coverage with the fewest,
most ordinary inputs (no boundary values, no state-transition corner cases).
It is NOT part of the final test suite in tests/; it exists to compare
coverage with fault-detection ability.
"""
import pytest

from bookstore.orders import Bookstore
from bookstore.pricing import discount_rate, order_total, shipping_fee


def test_discount_values():
    assert discount_rate(5000, True, False) == 10
    assert discount_rate(20000, True, False) == 15
    assert discount_rate(5000, False, True) == 5
    assert discount_rate(5000, False, False) == 0


def test_shipping_values():
    assert shipping_fee(20000, False, False) == 0
    assert shipping_fee(5000, True, False) == 500
    assert shipping_fee(5000, False, True) == 1500
    assert shipping_fee(5000, False, False) == 1000


def test_negative_subtotal():
    with pytest.raises(ValueError):
        discount_rate(-5, False, False)
    with pytest.raises(ValueError):
        shipping_fee(-5, False, False)


def test_total_example():
    assert order_total(5000, False, False, False) == 6000


def test_place_ship_cancel():
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 2, 1000)
    assert shop.stock["A"] == 3
    shop.ship("O1")
    shop.place("O2", "A", 1, 1000)
    shop.cancel("O2")
    assert shop.stock["A"] == 3


def test_invalid_orders():
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 1, 1000)
    with pytest.raises(ValueError):
        shop.place("O1", "A", 1, 1000)
    with pytest.raises(ValueError):
        shop.place("O2", "ZZ", 1, 1000)
    with pytest.raises(ValueError):
        shop.place("O2", "A", -3, 1000)
    with pytest.raises(ValueError):
        shop.place("O2", "A", 1, -1000)
    with pytest.raises(ValueError):
        shop.place("O2", "A", 50, 1000)


def test_invalid_transitions():
    shop = Bookstore({"A": 5})
    shop.place("O1", "A", 1, 1000)
    shop.ship("O1")
    with pytest.raises(ValueError):
        shop.ship("O1")
    shop.place("O2", "A", 1, 1000)
    shop.cancel("O2")
    with pytest.raises(ValueError):
        shop.cancel("O2")
