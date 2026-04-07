from django.urls import path
from .views import (
    home, signup, login_user, logout_user,
    product_list, fruits,  vegitables, dairy, add_to_cart, cart,
    buy_now, checkout, payment,place_order, search
)

urlpatterns = [
    path('', home, name='home'),
    path('signup/', signup, name='signup'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout'),
    
    path('search/', search, name='search'),
    path('products/', product_list, name='products'),
    path('all/', product_list, name='all'),
    path('fruits/', fruits, name='fruits'),
    path('vegitables/', vegitables, name='vegitables'),
    path('dairy/', dairy, name='dairy'),


    path('add-to-cart/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart, name='cart'),

    path('buy-now/<int:product_id>/', buy_now, name='buy_now'),
    path('checkout/', checkout, name='checkout'),
    


    path('payment/', payment, name='payment'),
    path('place_order',place_order,name='place_order')
]
