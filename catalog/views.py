from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .utils.cart_calc import calculate_cart_total

def home(request):
    return render(request, 'catalog/home.html')

def product_list(request):
    products = Product.objects.all()
    return render(request, 'catalog/product_list.html', {'products': products})

# --- Логика корзины ---

def add_to_cart(request, product_id):
    """Добавить товар в корзину (количество по умолчанию = 1)"""
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})

    # Если товар уже есть — увеличиваем количество, иначе добавляем
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1,
        }

    request.session['cart'] = cart
    return redirect('cart_detail')


def update_cart(request):
    """Изменить количество или удалить товар из корзины. Обрабатывает ошибки ввода."""
    cart = request.session.get('cart', {})
    errors = []

    if request.method == 'POST':
        # Проходим по всем товарам в корзине и обновляем количество
        for key, value in list(request.POST.items()):
            # key имеет вид 'qty_<id>', например 'qty_5'
            if key.startswith('qty_'):
                product_id = key.replace('qty_', '')
                try:
                    quantity = int(value)
                    if quantity <= 0:
                        # Если количество 0 или меньше — удаляем товар
                        cart.pop(product_id, None)
                    else:
                        # Обновляем количество
                        if product_id in cart:
                            cart[product_id]['quantity'] = quantity
                except ValueError:
                    # Обработка ошибки: если ввели не число
                    errors.append(f'Для товара ID {product_id} введено некорректное количество.')
                    # Оставляем старое значение, ничего не меняем

        request.session['cart'] = cart

        if errors:
            # Можно передать ошибки в шаблон, но для простоты просто редиректим
            # и пусть пользователь увидит, что данные не изменились
            pass

    return redirect('cart_detail')


def cart_detail(request):
    cart = request.session.get('cart', {})
    items = []

    for product_id, data in cart.items():
        line_total = data['price'] * data['quantity']
        items.append({
            'id': int(product_id),
            'name': data['name'],
            'price': data['price'],
            'quantity': data['quantity'],
            'line_total': line_total,
        })

    cart_for_calc = [
        {'price': item['price'], 'quantity': item['quantity']}
        for item in items
    ]

    totals = calculate_cart_total(cart_for_calc)

    context = {
        'items': items,
        'subtotal': totals['subtotal'],
        'discount_percent': totals['discount_percent'],
        'discount_amount': totals['discount_amount'],
        'total': totals['total'],
    }
    return render(request, 'catalog/cart.html', context)