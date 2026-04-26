from django.urls import path
from .views import home, product_detail

urlpatterns = [
    path('', home),
    path('product/<int:id>/', product_detail),
]