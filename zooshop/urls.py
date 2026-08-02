from django.contrib import admin
from django.urls import path
from catalog.views import home, product_list, add_to_cart, update_cart, cart_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('catalog/', product_list, name='product_list'),
    path('cart/', cart_detail, name='cart_detail'),
    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('update-cart/', update_cart, name='update_cart'),
]