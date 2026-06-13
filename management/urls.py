from django.urls import path
from .views import *

urlpatterns = [
    path('menu/', menu_list),
    path('orders/', order_list),
    path('reservations/', reservation_list),
    path('inventory/', inventory_list),
]