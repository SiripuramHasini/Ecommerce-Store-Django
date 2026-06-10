from django.contrib.auth.views import LoginView
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('place-order/', views.place_order, name='place_order'),
    path('register/', views.register, name='register'),
    path(
    'login/',
    LoginView.as_view(
        template_name='login.html',
        next_page='/'
    ),
    name='login'
),
path('logout/', views.logout_user, name='logout'),
]