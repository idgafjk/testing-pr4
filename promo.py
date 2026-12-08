AUTHOR = "Лавров В.О., З-41, варіант 2"

STUDENT_RATE = 0.10
SALE50_AMOUNT = 50


def apply_promo(price, code):
    if price < 0:
        raise ValueError("ціна не може бути від'ємною")
    code = (code or "").strip().upper()
    if code == "":
        return round(price, 2)
    if code == "STUDENT":
        return round(price * (1 - STUDENT_RATE), 2)
    if code == "SALE50":
        return round(max(price - SALE50_AMOUNT, 0), 2)
    raise ValueError(f"невідомий промокод: {code}")
