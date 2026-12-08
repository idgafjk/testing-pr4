import pytest

from promo import apply_promo


def test_student_code_takes_ten_percent_off_200():
    price = 200

    result = apply_promo(price, "STUDENT")

    assert result == 180.0


def test_sale50_on_40_does_not_go_below_zero():
    price = 40

    result = apply_promo(price, "SALE50")

    assert result == 0


def test_sale50_on_exactly_50_gives_zero():
    price = 50

    result = apply_promo(price, "SALE50")

    assert result == 0


def test_sale50_on_200_subtracts_fifty():
    price = 200

    result = apply_promo(price, "SALE50")

    assert result == 150


def test_empty_code_keeps_price():
    price = 200

    result = apply_promo(price, "")

    assert result == 200


def test_none_code_keeps_price():
    price = 120

    result = apply_promo(price, None)

    assert result == 120


def test_unknown_code_is_rejected():
    price = 200

    with pytest.raises(ValueError, match="невідомий промокод"):
        apply_promo(price, "BLACKFRIDAY")


def test_negative_price_is_rejected():
    price = -1

    with pytest.raises(ValueError, match="від'ємною"):
        apply_promo(price, "STUDENT")


def test_student_discount_is_rounded_to_kopecks():
    price = 99.99

    result = apply_promo(price, "STUDENT")

    assert result == 89.99


def test_code_in_lower_case_with_spaces_still_works():
    price = 200

    result = apply_promo(price, "  student ")

    assert result == 180.0


@pytest.mark.parametrize("price", [0, 0.0])
def test_zero_price_stays_zero_with_student(price):
    result = apply_promo(price, "STUDENT")

    assert result == 0
