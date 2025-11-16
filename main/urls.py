from django.urls import path
from .views import *
urlpatterns = [
    path("",index,name="index"),
    path("about/",about,name="about"),
    path("menu/",menu,name="menu"),
    path("services/",services,name="services"),
    path("contact/",contact,name="contact"),
    
    path("register/",register,name="register"),
    path("login/",log_in,name="log_in"),
    path("logout/",logout,name="log_out")
    
    
    
]
