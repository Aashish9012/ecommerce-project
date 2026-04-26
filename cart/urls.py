from django.urls import path
from .views import add_to_cart, cart_view, remove_from_cart, checkout,success

urlpatterns = [
    path('', cart_view),
    path('add/<int:id>/', add_to_cart),
    path('remove/<int:id>/', remove_from_cart),
    path('checkout/', checkout),
    path('success/', success),
]