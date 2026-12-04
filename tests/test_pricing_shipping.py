"""Shipping rules (R1, R5-R7) -- derived from the shipping decision table and
the boundary values 14999 / 15000 / 15001."""
import pytest

from bookstore.pricing import shipping_fee


# ---- complete decision table: 8 rules, free-shipping threshold at 15,000 ------
# (subtotal, premium, express, expected fee)
COMPLETE_TABLE = [
    pytest.param(20000, True, True, 0, id="S1-free-premium-express"),
    pytest.param(20000, True, False, 0, id="S2-free-premium-standard"),
    pytest.param(20000, False, True, 0, id="S3-free-regular-express"),
    pytest.param(20000, False, False, 0, id="S4-free-regular-standard"),
    pytest.param(5000, True, True, 500, id="S5-below-premium-express"),
    pytest.param(5000, True, False, 500, id="S6-below-premium-standard"),
    pytest.param(5000, False, True, 1500, id="S7-below-regular-express"),
    pytest.param(5000, False, False, 1000, id="S8-below-regular-standard"),
]


@pytest.mark.req("R5", "R6", "R7")
@pytest.mark.parametrize("subtotal, premium, express, expected", COMPLETE_TABLE)
def test_complete_decision_table(subtotal, premium, express, expected):
    assert shipping_fee(subtotal, premium, express) == expected


# ---- boundary values around the free-shipping threshold -----------------------
@pytest.mark.req("R5", "R6", "R7")
@pytest.mark.parametrize(
    "premium, express, fee_below",
    [(False, False, 1000), (False, True, 1500), (True, False, 500), (True, True, 500)],
    ids=["regular", "regular-express", "premium", "premium-express"],
)
def test_free_shipping_boundary(premium, express, fee_below):
    assert shipping_fee(14999, premium, express) == fee_below
    assert shipping_fee(15000, premium, express) == 0
    assert shipping_fee(15001, premium, express) == 0


@pytest.mark.req("R6", "R7")
@pytest.mark.parametrize("subtotal", [0, 1, 9999, 10000, 10001])
def test_fee_below_threshold_does_not_depend_on_subtotal(subtotal):
    assert shipping_fee(subtotal, False, False) == 1000
    assert shipping_fee(subtotal, False, True) == 1500
    assert shipping_fee(subtotal, True, False) == 500


@pytest.mark.req("R6")
def test_premium_rate_wins_over_express_surcharge():
    # Requirement R6/R7: express only applies to non-premium customers.
    assert shipping_fee(100, True, True) == 500
    assert shipping_fee(100, True, True) < shipping_fee(100, False, True)


# ---- invalid input and the zero subtotal --------------------------------------
@pytest.mark.req("R1")
@pytest.mark.parametrize("premium", [True, False])
@pytest.mark.parametrize("express", [True, False])
@pytest.mark.parametrize("subtotal", [-1, -15000])
def test_negative_subtotal_is_rejected(subtotal, premium, express):
    with pytest.raises(ValueError):
        shipping_fee(subtotal, premium, express)


@pytest.mark.req("R1", "R7")
def test_zero_subtotal_is_charged_normal_shipping():
    assert shipping_fee(0, False, False) == 1000
