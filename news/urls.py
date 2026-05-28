from .views import *
from .views import get_category
from django.urls import path
from . import views

urlpatterns = [
    path('', index),
    path('category/<int:pk>/', views.get_category, name='category'),

]