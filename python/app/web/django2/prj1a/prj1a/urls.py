from django.contrib import admin
from django.urls import path
from app1er1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.homePage),
    path('er1ucompute',views.er1ucalculate),
]
