from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home),
    path('upload/', views.upload_product),
]