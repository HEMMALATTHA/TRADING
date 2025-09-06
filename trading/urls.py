from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('register', views.register_view, name="register"),
     path('login', views.login_view, name='login'), 
      path('about', views.about_view, name='about'), 
      path('stocks', views.stocks_view, name='stocks'), 
      path('futures', views.futures_view, name='futures'),
     path("mutual/", views.mutual, name="mutual"),
     path("personal/", views.personal, name="personal"),
     path("partner/", views.partner, name="partner"),

]
