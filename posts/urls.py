from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('posts/', views.post_list),
    path('posts/create/', views.post_create),
    path('posts/<int:pk>/', views.post_detail),
    path('posts/<int:pk>/update/', views.post_update),
    path('posts/<int:pk>/delete/', views.post_delete),
]
