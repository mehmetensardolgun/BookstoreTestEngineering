"""Discount rules (requirements R1-R4) -- derived from the discount decision
table and the subtotal boundary values 0, 9999, 10000, 10001."""
import pytest

from bookstore.pricing import discount_rate


# ---- complete decision table: 8 rules, subtotal threshold at 10,000 ----------
# (subtotal, premium, coupon, expected %)
COMPLETE_TABLE = [
    pytest.param(12000, True, True, 15, id="D1-premium-high-coupon"),
    pytest.param(12000, True, False, 15, id="D2-premium-high-nocoupon"),
    pytest.param(5000, True, True, 10, id="D3-premium-low-coupon"),
    pytest.param(5000, True, False, 10, id="D4-premium-low-nocoupon"),
    pytest.param(12000, False, True, 5, id="D5-regular-high-coupon"),
    pytest.param(12000, False, False, 0, id="D6-regular-high-nocoupon"),
    pytest.param(5000, False, True, 5, id="D7-regular-low-coupon"),
    pytest.param(5000, False, False, 0, id="D8-regular-low-nocoupon"),
]


@pytest.mark.req("R2", "R3", "R4")
@pytest.mark.parametrize("subtotal, premium, coupon, expected", COMPLETE_TABLE)
def test_complete_decision_table(subtotal, premium, coupon, expected):
    assert discount_rate(subtotal, premium, coupon) == expected


# ---- boundary values around the 10,000 premium threshold ----------------------
@pytest.mark.req("R2")
@pytest.mark.parametrize(
    "subtotal, expected",
    [
        (0, 10),
        (1, 10),
        (9999, 10),
        (10000, 15),   # "at least 10,000" -> the boundary itself earns 15%
        (10001, 15),
        (1_000_000, 15),
    ],
)
def test_premium_threshold_boundary(subtotal, expected):
    assert discount_rate(subtotal, True, False) == expected


@pytest.mark.req("R2", "R4")
@pytest.mark.parametrize("subtotal", [9999, 10000, 10001])
def test_premium_boundary_is_unaffected_by_coupon(subtotal):
    with_coupon = discount_rate(subtotal, True, True)
    without_coupon = discount_rate(subtotal, True, False)
    assert with_coupon == without_coupon


@pytest.mark.req("R3")
@pytest.mark.parametrize("subtotal", [0, 1, 9999, 10000, 10001, 14999, 15000])
def test_regular_customer_coupon_ignores_subtotal(subtotal):
    assert discount_rate(subtotal, False, True) == 5
    assert discount_rate(subtotal, False, False) == 0


@pytest.mark.req("R4")
def test_premium_and_coupon_do_not_stack():
    # 15 + 5 or 10 + 5 would be the stacked values
    assert discount_rate(20000, True, True) == 15
    assert discount_rate(100, True, True) == 10


# ---- invalid input and the zero subtotal --------------------------------------
@pytest.mark.req("R1")
@pytest.mark.parametrize("premium", [True, False])
@pytest.mark.parametrize("coupon", [True, False])
@pytest.mark.parametrize("subtotal", [-1, -100, -10000])
def test_negative_subtotal_is_rejected(subtotal, premium, coupon):
    with pytest.raises(ValueError):
        discount_rate(subtotal, premium, coupon)


@pytest.mark.req("R1")
def test_zero_subtotal_is_valid():
    assert discount_rate(0, False, False) == 0
    assert discount_rate(0, False, True) == 5
    assert discount_rate(0, True, False) == 10
