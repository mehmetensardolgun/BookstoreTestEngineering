"""Repaired version of flaky_demo/before.

  * isolation: every test gets a fresh Bookstore from a fixture;
  * controlled dependency: the random quantity comes from a seeded
    random.Random instance and is limited to the available stock, and the
    test also covers the fixed boundary values explicitly.
"""
import random

import pytest

from bookstore.orders import Bookstore


@pytest.fixture
def shop():
    return Bookstore({"A": 5})


def test_stock_is_full_at_start(shop):
    assert shop.stock["A"] == 5


def test_place_an_order(shop):
    shop.place("O1", "A", 2, 1000)
    assert shop.stock["A"] == 3


@pytest.mark.parametrize("quantity", [1, 2, 3, 4, 5])
def test_every_quantity_up_to_the_stock_can_be_ordered(shop, quantity):
    shop.place("R1", "A", quantity, 1000)
    assert shop.stock["A"] == 5 - quantity


def test_seeded_random_quantity_can_be_ordered(shop):
    rng = random.Random(2024)             # controlled source of randomness
    quantity = rng.randint(1, 5)
    shop.place("R1", "A", quantity, 1000)
    assert shop.stock["A"] == 5 - quantity
