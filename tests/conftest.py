"""Shared pytest configuration for the bookstore test suite.

The ``req`` marker links a test to one or more requirement identifiers from
docs/requirements_traceability.md (R1 ... R21), so that the traceability
matrix can be regenerated from the code with tools/gen_traceability.py.
"""
import pytest

from bookstore.orders import Bookstore


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "req(*ids): requirement identifier(s) covered by the test"
    )


@pytest.fixture
def shop():
    """A fresh store for every test: SKU A has 5 copies, B has 10, E has none."""
    return Bookstore({"A": 5, "B": 10, "E": 0})


@pytest.fixture
def placed(shop):
    """A fresh store that already holds order O1 (2 x A at 2000 cents)."""
    shop.place("O1", "A", 2, 2000)
    return shop
