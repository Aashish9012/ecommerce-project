from django.urls import path
from .views import order_success

urlpatterns = [
    path('success/', order_success, name='order_success'),
]