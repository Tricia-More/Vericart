from django.urls import path 
from . import views
from .views import catalog,cart, edit, update, pay


urlpatterns = [
    path('add', views.add, name='add'),
    path('land', views.land, name='land'),
    path('catalog', views.catalog, name='catalog'),
    path('cart/<int:product_id>', views.cart, name='cart'),
    #path('cart/<int:product_id>/', views.cart, name='cart_with_product'),
    path('edit/<int:product_id>', edit, name='edit'),
    path('update/<int:product_id>', update, name='update'),
    path('pay', pay, name='pay'),
]


