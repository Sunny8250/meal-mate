from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('signin/', views.signin),
    path('signup/', views.signup),
    path('handle_login/', views.handle_login, name='handle_login'),
    path('handle_signup/', views.handle_signup, name='handle_signup'),
    path('handle_login/restaurant_page/', views.restaurant_page, name='restaurant_page/'),
    path('restaurants/', views.add_restaurant, name='add_restaurant'),
]