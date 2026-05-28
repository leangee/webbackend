from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('category/<int:pk>/', views.get_category, name='category'),
    path('add-news/', views.add_news, name='add_news'),
]