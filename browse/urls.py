from django.urls import path
from . import views

urlpatterns = [
    path('', views.browse),
    path('add/<int:product_id>/', views.add_to_cart),
]