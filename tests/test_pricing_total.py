"""Order total (R1, R8-R10). Expected values were worked out by hand from the
requirements, e.g. 9999 premium: discount 9999*10/100 = 999.9 -> 999, so the
total is 9999 - 999 + 500 = 9500."""
import pytest

from bookstore.pricing import order_total


# (subtotal, premium, coupon, express, expected total)
TOTAL_CASES = [
    pytest.param(0, False, False, False, 1000, id="zero-regular"),
    pytest.param(0, True, False, False, 500, id="zero-premium"),
    pytest.param(1, False, True, False, 1001, id="tiny-coupon-discount-floors-to-0"),
    pytest.param(5000, False, False, False, 6000, id="regular-plain"),
    pytest.param(5000, False, False, True, 6500, id="regular-express"),
    pytest.param(5000, False, True, False, 5750, id="regular-coupon"),   # 5000-250+1000
    pytest.param(5000, True, False, False, 5000, id="premium-low"),      # 5000-500+500
    pytest.param(9999, True, False, False, 9500, id="premium-just-below-10000"),
    pytest.param(10000, True, False, False, 9000, id="premium-at-10000"),  # 10000-1500+500
    pytest.param(10001, True, False, False, 9001, id="premium-just-above-10000"),
    pytest.param(14999, False, True, False, 15250, id="coupon-just-below-free-shipping"),
    pytest.param(15000, False, False, False, 15000, id="regular-free-shipping-at-15000"),
    pytest.param(15000, True, False, False, 12750, id="premium-at-15000"),  # 15000-2250+0
    pytest.param(20000, True, True, True, 17000, id="premium-coupon-express-large"),
]


@pytest.mark.req("R8")
@pytest.mark.parametrize("subtotal, premium, coupon, express, expected", TOTAL_CASES)
def test_order_total_worked_examples(subtotal, premium, coupon, express, expected):
    assert order_total(subtotal, premium, coupon, express) == expected


@pytest.mark.req("R9")
@pytest.mark.parametrize(
    "subtotal, premium, coupon, expected",
    [
        (39, False, True, 1038),    # 5% of 39 = 1.95 -> 1   (not 2)
        (19, False, True, 1019),    # 5% of 19 = 0.95 -> 0   (not 1)
        (15, True, False, 514),     # 10% of 15 = 1.5 -> 1   (not 2)
        (9999, False, True, 10500),  # 5% of 9999 = 499.95 -> 499
    ],
)
def test_discount_is_rounded_down(subtotal, premium, coupon, expected):
    assert order_total(subtotal, premium, coupon, False) == expected


@pytest.mark.req("R10")
def test_shipping_is_decided_by_original_subtotal_not_discounted_one():
    # 15000 with 15% discount is 12750 after discount, which is below the free
    # shipping threshold, yet shipping must still be free.
    assert order_total(15000, True, False, False) == 12750
    # coupon: 14250 after discount, still free
    assert order_total(15000, False, True, False) == 14250


@pytest.mark.req("R1")
@pytest.mark.parametrize("subtotal", [-1, -5000])
def test_negative_subtotal_is_rejected(subtotal):
    with pytest.raises(ValueError):
        order_total(subtotal, False, False, False)
    with pytest.raises(ValueError):
        order_total(subtotal, True, True, True)


@pytest.mark.req("R8")
def test_total_is_an_integer_number_of_cents():
    assert isinstance(order_total(39, False, True, False), int)
