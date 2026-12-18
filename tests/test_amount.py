from decimal import Decimal

from pypebbles.amount import Amount


def test_should_parse_a_decimal_text() -> None:
    assert Amount.parse("12.5").as_decimal() == Decimal("12.5")


def test_should_add_amounts_sharing_an_exponent() -> None:
    total = Amount(150, 100).add(Amount(250, 100))

    assert (total.value, total.exponent) == (400, 100)


def test_should_add_amounts_with_different_exponents() -> None:
    assert Amount(1, 2).add(Amount(1, 3)) == Amount(5, 6)


def test_should_subtract_by_negating() -> None:
    assert Amount(5, 1).subtract(Amount(2, 1)) == Amount(3, 1)
    assert Amount(2, 1).negate() == Amount(-2, 1)


def test_should_multiply_and_reduce() -> None:
    product = Amount(2, 3).multiply(Amount(3, 4))

    assert (product.value, product.exponent) == (1, 2)


def test_should_divide_by_multiplying_the_inverse() -> None:
    assert Amount(1, 2).divide(Amount(1, 4)) == Amount(2, 1)


def test_should_not_invert_zero() -> None:
    zero = Amount(0, 5)

    assert zero.invert() is zero


def test_should_invert_by_swapping_value_and_exponent() -> None:
    inverted = Amount(2, 5).invert()

    assert (inverted.value, inverted.exponent) == (5, 2)


def test_should_reduce_only_when_asked() -> None:
    amount = Amount(10, 100)

    assert amount.reduce(when=False) is amount
    assert (amount.reduce().value, amount.reduce().exponent) == (1, 10)


def test_should_compare_with_amounts_and_decimals() -> None:
    assert Amount(1, 2) == Amount(2, 4)
    assert Amount(1, 2) == Decimal("0.5")
    assert Amount(1, 2) != Amount(1, 3)


def test_should_hash_equal_amounts_alike() -> None:
    assert hash(Amount(1, 2)) == hash(Amount(2, 4))
    assert len({Amount(1, 2), Amount(2, 4)}) == 1


def test_should_convert_to_float() -> None:
    assert float(Amount(1, 4)) == 0.25
