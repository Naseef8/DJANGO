from django.contrib import admin
from django.urls import path,include

from Myapp import views

urlpatterns = [
    path('user_details/', views.user_details),
    path('user_details_POST/', views.user_details_POST),
    path('viewuser/', views.viewuser),
    path('deleteuserdetails/<id>',views.deleteuserdetails),
    path('edituser/<id>',views.edituser),
    path('edituser_post/',views.edituser_post),
  
]