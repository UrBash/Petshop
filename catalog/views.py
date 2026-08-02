from django.shortcuts import render, get_object_or_404, redirect
from .models import Product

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
    """Страница корзины: расчёт итоговой цены и скидки"""
    cart = request.session.get('cart', {})
    items = []
    subtotal = 0.0

    for product_id, data in cart.items():
        # Пересчитываем стоимость позиции
        line_total = data['price'] * data['quantity']
        subtotal += line_total
        items.append({
            'id': int(product_id),
            'name': data['name'],
            'price': data['price'],
            'quantity': data['quantity'],
            'line_total': line_total,
        })

    # Пример простой скидки: если сумма больше 5000 ₽ — скидка 10%
    discount_percent = 10 if subtotal > 5000 else 0
    discount_amount = subtotal * (discount_percent / 100)
    total = subtotal - discount_amount

    context = {
        'items': items,
        'subtotal': subtotal,
        'discount_percent': discount_percent,
        'discount_amount': discount_amount,
        'total': total,
    }
    return render(request, 'catalog/cart.html', context)