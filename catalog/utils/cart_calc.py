def calculate_cart_total(cart_items):
    subtotal = 0.0
    for item in cart_items:
        price = item['price']
        qty = item['quantity']

        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError(f"Некорректная цена: {price}")
        if not isinstance(qty, int) or qty < 0:
            raise ValueError(f"Некорректное количество: {qty}")

        subtotal += price * qty

    discount_percent = 10 if subtotal > 5000 else 0
    discount_amount = subtotal * (discount_percent / 100)
    total = subtotal - discount_amount

    return {
        "subtotal": subtotal,
        "discount_percent": discount_percent,
        "discount_amount": discount_amount,
        "total": total,
    }