from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),  # localhost:8000/posts/
    
    # localhost:8000/posts/create/
    path('create/', views.post_create, name='post_create'),
    
    # localhost:8000/posts/1/
    path('<int:pk>/', views.post_details, name='post_details'),
    
    # localhost:8000/posts/1/update/
    path('<int:pk>/update/', views.post_update, name='post_update'),
    
    # localhost:8000/posts/1/delete/
    path('<int:pk>/delete/', views.post_delete, name='post_delete'),
]
