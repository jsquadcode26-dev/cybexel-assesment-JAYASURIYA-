from django.urls import path

from .views import add_to_cart_view, list_cart_view, remove_from_cart_view

urlpatterns = [
    path('cart/add', add_to_cart_view, name='cart-add'),
    path('cart', list_cart_view, name='cart-list'),
    path('cart/remove', remove_from_cart_view, name='cart-remove'),
]
