"""Order placement (R11-R17): equivalence partitions and boundaries for order
ID, SKU, quantity, unit price and stock, plus the no-side-effect rule."""
import copy

import pytest

from bookstore.orders import Bookstore


def snapshot(shop):
    """Deep copy of everything an invalid operation must leave untouched."""
    return copy.deepcopy((shop.stock, shop.orders))


# ---- successful orders ----------------------------------------------------------
@pytest.mark.req("R17")
def test_successful_order_updates_stock_and_stores_a_placed_order(shop):
    total = shop.place("O1", "A", 2, 2000)
    assert shop.stock["A"] == 3
    order = shop.orders["O1"]
    assert order["status"] == "PLACED"
    assert order["sku"] == "A"
    assert order["quantity"] == 2
    assert order["total"] == total


@pytest.mark.req("R8", "R17")
def test_place_returns_the_calculated_total(shop):
    # subtotal 4000, regular customer, no coupon, standard shipping
    assert shop.place("O1", "A", 2, 2000) == 5000


@pytest.mark.req("R8", "R17")
@pytest.mark.parametrize(
    "flags, expected",
    [
        ({}, 5000),
        ({"premium": True}, 4000 - 400 + 500),
        ({"coupon": True}, 4000 - 200 + 1000),
        ({"express": True}, 4000 + 1500),
        ({"premium": True, "coupon": True, "express": True}, 4000 - 400 + 500),
    ],
    ids=["plain", "premium", "coupon", "express", "all-flags"],
)
def test_flags_are_passed_through_to_pricing(shop, flags, expected):
    assert shop.place("O1", "A", 2, 2000, **flags) == expected
    assert shop.orders["O1"]["total"] == expected


@pytest.mark.req("R17")
def test_order_total_uses_quantity_times_unit_price(shop):
    # 3 x 3333 = 9999 -> premium 10% = 999 -> 9999 - 999 + 500
    assert shop.place("O1", "A", 3, 3333, premium=True) == 9500


@pytest.mark.req("R17")
def test_ordering_one_sku_leaves_other_skus_alone(shop):
    shop.place("O1", "A", 1, 100)
    assert shop.stock == {"A": 4, "B": 10, "E": 0}


@pytest.mark.req("R11", "R17")
def test_several_orders_accumulate_on_the_same_sku(shop):
    shop.place("O1", "A", 1, 100)
    shop.place("O2", "A", 3, 100)
    assert shop.stock["A"] == 1
    assert set(shop.orders) == {"O1", "O2"}


# ---- stock boundaries -----------------------------------------------------------
@pytest.mark.req("R15")
def test_ordering_exactly_the_available_stock_is_allowed(shop):
    shop.place("O1", "A", 5, 100)
    assert shop.stock["A"] == 0
    assert shop.orders["O1"]["status"] == "PLACED"


@pytest.mark.req("R15")
def test_ordering_one_less_than_available_stock(shop):
    shop.place("O1", "A", 4, 100)
    assert shop.stock["A"] == 1


@pytest.mark.req("R15")
def test_ordering_one_more_than_available_stock_is_rejected(shop):
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "A", 6, 100)
    assert snapshot(shop) == before


@pytest.mark.req("R15")
def test_nothing_can_be_ordered_when_stock_is_zero(shop):
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "E", 1, 100)
    assert snapshot(shop) == before


@pytest.mark.req("R15")
def test_stock_is_exhausted_by_earlier_orders(shop):
    shop.place("O1", "A", 5, 100)
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O2", "A", 1, 100)
    assert snapshot(shop) == before


@pytest.mark.req("R15")
def test_cancelled_stock_can_be_ordered_again(shop):
    shop.place("O1", "A", 4, 100)
    shop.cancel("O1")
    shop.place("O2", "A", 4, 100)
    assert shop.stock["A"] == 1


# ---- quantity partitions --------------------------------------------------------
@pytest.mark.req("R13", "R16")
@pytest.mark.parametrize("quantity", [0, -1, -5])
def test_non_positive_quantity_is_rejected(shop, quantity):
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "A", quantity, 100)
    assert snapshot(shop) == before


@pytest.mark.req("R13")
def test_smallest_valid_quantity_is_one(shop):
    shop.place("O1", "A", 1, 100)
    assert shop.stock["A"] == 4


# ---- unit price partitions ------------------------------------------------------
@pytest.mark.req("R14", "R16")
@pytest.mark.parametrize("price", [0, -1, -2000])
def test_non_positive_unit_price_is_rejected(shop, price):
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "A", 1, price)
    assert snapshot(shop) == before


@pytest.mark.req("R14")
def test_smallest_valid_unit_price_is_one_cent(shop):
    assert shop.place("O1", "A", 1, 1) == 1 + 1000


# ---- SKU and order ID partitions ------------------------------------------------
@pytest.mark.req("R12", "R16")
@pytest.mark.parametrize("sku", ["Z", "", "a"])
def test_unknown_sku_is_rejected(shop, sku):
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", sku, 1, 100)
    assert snapshot(shop) == before


@pytest.mark.req("R11", "R16")
def test_duplicate_order_id_is_rejected_and_first_order_is_kept(shop):
    shop.place("O1", "A", 2, 2000)
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "B", 1, 500)
    assert snapshot(shop) == before


@pytest.mark.req("R11")
def test_order_id_stays_taken_after_cancellation(shop):
    shop.place("O1", "A", 1, 100)
    shop.cancel("O1")
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "A", 1, 100)
    assert snapshot(shop) == before


@pytest.mark.req("R11")
def test_order_ids_are_case_sensitive(shop):
    shop.place("o1", "A", 1, 100)
    shop.place("O1", "A", 1, 100)
    assert len(shop.orders) == 2


# ---- several invalid inputs at once ---------------------------------------------
@pytest.mark.req("R16")
def test_order_with_multiple_problems_is_rejected_without_changes(shop):
    before = snapshot(shop)
    with pytest.raises(ValueError):
        shop.place("O1", "Z", -1, 0)
    assert snapshot(shop) == before


@pytest.mark.req("R16")
def test_failed_order_does_not_consume_its_order_id(shop):
    with pytest.raises(ValueError):
        shop.place("O1", "A", 6, 100)
    shop.place("O1", "A", 1, 100)
    assert shop.orders["O1"]["status"] == "PLACED"


@pytest.mark.req("R11")
def test_independent_stores_do_not_share_state():
    first = Bookstore({"A": 2})
    second = Bookstore({"A": 2})
    first.place("O1", "A", 1, 100)
    assert second.stock["A"] == 2
    assert second.orders == {}


# ---- added after mutation round 1 (mutant M24 survived) ---------------------------
@pytest.mark.req("A1")
def test_store_keeps_its_own_copy_of_the_initial_stock():
    # Assumption A1 (not stated in the brief): the constructor takes a snapshot,
    # so orders never modify the dictionary the caller passed in, and later
    # edits to that dictionary do not leak into the store.
    initial = {"A": 5}
    shop = Bookstore(initial)
    shop.place("O1", "A", 2, 100)
    assert initial == {"A": 5}
    initial["A"] = 99
    assert shop.stock["A"] == 3
