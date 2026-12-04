"""Order lifecycle (R18-R21), derived from the state-transition table.

              | ship()                   | cancel()
  ------------+--------------------------+-------------------------------
  PLACED      | SHIPPED (stock same)     | CANCELLED (stock restored)
  SHIPPED     | ValueError, no change    | ValueError, no change
  CANCELLED   | ValueError, no change    | ValueError, no change
  (unknown)   | KeyError                 | KeyError
"""
import copy

import pytest


def snapshot(shop):
    return copy.deepcopy((shop.stock, shop.orders))


# ---- valid transitions ----------------------------------------------------------
@pytest.mark.req("R18")
def test_ship_moves_placed_order_to_shipped_without_touching_stock(placed):
    stock_before = dict(placed.stock)
    placed.ship("O1")
    assert placed.orders["O1"]["status"] == "SHIPPED"
    assert placed.stock == stock_before


@pytest.mark.req("R19")
def test_cancel_moves_placed_order_to_cancelled_and_restores_stock(placed):
    assert placed.stock["A"] == 3
    placed.cancel("O1")
    assert placed.orders["O1"]["status"] == "CANCELLED"
    assert placed.stock["A"] == 5


@pytest.mark.req("R19")
def test_cancel_restores_stock_only_for_the_ordered_sku(shop):
    shop.place("O1", "A", 2, 100)
    shop.place("O2", "B", 4, 100)
    shop.cancel("O2")
    assert shop.stock == {"A": 3, "B": 10, "E": 0}


@pytest.mark.req("R18", "R19")
def test_ship_and_cancel_keep_the_other_order_fields(placed):
    placed.ship("O1")
    order = placed.orders["O1"]
    assert (order["sku"], order["quantity"], order["total"]) == ("A", 2, 5000)


@pytest.mark.req("R18", "R19")
def test_orders_are_processed_independently(shop):
    shop.place("O1", "A", 1, 100)
    shop.place("O2", "A", 1, 100)
    shop.ship("O1")
    shop.cancel("O2")
    assert shop.orders["O1"]["status"] == "SHIPPED"
    assert shop.orders["O2"]["status"] == "CANCELLED"
    assert shop.stock["A"] == 4


# ---- invalid transitions out of SHIPPED -----------------------------------------
@pytest.mark.req("R20")
def test_shipped_order_cannot_be_shipped_again(placed):
    placed.ship("O1")
    before = snapshot(placed)
    with pytest.raises(ValueError):
        placed.ship("O1")
    assert snapshot(placed) == before


@pytest.mark.req("R19", "R20")
def test_shipped_order_cannot_be_cancelled(placed):
    placed.ship("O1")
    before = snapshot(placed)
    with pytest.raises(ValueError):
        placed.cancel("O1")
    assert snapshot(placed) == before
    assert placed.orders["O1"]["status"] == "SHIPPED"
    assert placed.stock["A"] == 3


# ---- invalid transitions out of CANCELLED ---------------------------------------
@pytest.mark.req("R18", "R20")
def test_cancelled_order_cannot_be_shipped(placed):
    placed.cancel("O1")
    before = snapshot(placed)
    with pytest.raises(ValueError):
        placed.ship("O1")
    assert snapshot(placed) == before
    assert placed.orders["O1"]["status"] == "CANCELLED"


@pytest.mark.req("R19", "R20")
def test_cancelling_twice_restores_stock_exactly_once(placed):
    placed.cancel("O1")
    assert placed.stock["A"] == 5
    before = snapshot(placed)
    with pytest.raises(ValueError):
        placed.cancel("O1")
    assert snapshot(placed) == before
    assert placed.stock["A"] == 5


# ---- unknown order IDs ----------------------------------------------------------
@pytest.mark.req("R21")
@pytest.mark.parametrize("action", ["ship", "cancel"])
def test_unknown_order_id_raises_key_error(shop, action):
    before = snapshot(shop)
    with pytest.raises(KeyError):
        getattr(shop, action)("NOPE")
    assert snapshot(shop) == before


@pytest.mark.req("R21")
@pytest.mark.parametrize("action", ["ship", "cancel"])
def test_unknown_order_id_is_not_a_value_error(placed, action):
    # KeyError and ValueError are unrelated; make sure the right one is raised.
    with pytest.raises(KeyError):
        getattr(placed, action)("O2")


@pytest.mark.req("R21")
def test_failed_order_never_becomes_shippable(shop):
    with pytest.raises(ValueError):
        shop.place("O1", "A", 99, 100)
    with pytest.raises(KeyError):
        shop.ship("O1")


# ---- complete short paths through the lifecycle ----------------------------------
@pytest.mark.req("R17", "R18", "R20")
def test_full_happy_path_place_then_ship(shop):
    shop.place("O1", "B", 9, 100)
    shop.ship("O1")
    assert shop.stock["B"] == 1
    assert shop.orders["O1"]["status"] == "SHIPPED"


@pytest.mark.req("R17", "R19", "R20")
def test_full_cancel_path_place_cancel_then_nothing_else_works(shop):
    shop.place("O1", "B", 9, 100)
    shop.cancel("O1")
    for action in ("ship", "cancel"):
        with pytest.raises(ValueError):
            getattr(shop, action)("O1")
    assert shop.stock["B"] == 10
