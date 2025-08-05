from django.urls import path
from . import views

app_name = 'ArenaCore'

urlpatterns = [
    path('', views.home, name='home'),
    path('categories/', views.categories_table, name='categories_table'),
    path('products/', views.products_table, name='products_table'),
    path('orders/', views.orders_table, name='orders_table'),
]
