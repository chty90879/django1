from django.contrib import admin
from django.urls import path    
from dbyy import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('users/', views.user_list)

]
