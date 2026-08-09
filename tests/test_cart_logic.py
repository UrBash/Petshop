from catalog.utils.cart_calc import calculate_cart_total

def test_calculate_cart_total_normal_case():
    cart_items = [
        {"price": 1000, "quantity": 2},
        {"price": 900, "quantity": 3},
    ]
    result = calculate_cart_total(cart_items)
    assert result["subtotal"] == 4700.0
    assert result["discount_percent"] == 0
    assert result["discount_amount"] == 0.0
    assert result["total"] == 4700.0


def test_calculate_cart_total_with_discount():
    cart_items = [{"price": 2000, "quantity": 3}]
    result = calculate_cart_total(cart_items)
    assert result["subtotal"] == 6000.0
    assert result["discount_percent"] == 10
    assert result["discount_amount"] == 600.0
    assert result["total"] == 5400.0


def test_calculate_cart_total_empty_cart():
    cart_items = []
    result = calculate_cart_total(cart_items)
    assert result["subtotal"] == 0.0
    assert result["discount_percent"] == 0
    assert result["discount_amount"] == 0.0
    assert result["total"] == 0.0


def test_calculate_cart_total_invalid_price_type():
    cart_items = [{"price": "дорого", "quantity": 1}]
    try:
        calculate_cart_total(cart_items)
        assert False, "Ожидалось исключение ValueError"
    except ValueError:
        pass


def test_calculate_cart_total_negative_price():
    cart_items = [{"price": -100, "quantity": 1}]
    try:
        calculate_cart_total(cart_items)
        assert False, "Ожидалось исключение ValueError"
    except ValueError:
        pass


def test_calculate_cart_total_negative_quantity():
    cart_items = [{"price": 100, "quantity": -1}]
    try:
        calculate_cart_total(cart_items)
        assert False, "Ожидалось исключение ValueError"
    except ValueError:
        pass