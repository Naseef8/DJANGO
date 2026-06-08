from django.contrib import admin
from django.urls import path

from Myapp import views

urlpatterns = [
    path('login_get/', views.login_get),
    path('admin_home', views.admin_home),
    path('addcategory/', views.addcategory),
    path(' addproduct/', views.addproduct),
    path('sendreplay/', views.sendreplay),
    path('viewcategory/', views.viewcategory),
    path('iewcomplaint/', views.viewcomplaint),
    path('userviewcategory/', views.userviewcategory),
    path('userviewcomplaint/', views.userviewcomplaint),
    path('viewproduct/', views.viewproduct),
    path('register/', views.register),
    
    

]
