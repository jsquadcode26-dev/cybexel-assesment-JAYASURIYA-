from django.urls import path

from .views import checkout_view, orders_list_view

urlpatterns = [
    path('checkout', checkout_view, name='checkout'),
    path('orders', orders_list_view, name='orders-list'),
]
