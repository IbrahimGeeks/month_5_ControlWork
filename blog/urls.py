from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.PostListCreateAPIView.as_view(), name='posts'),
    path('posts/<int:id>/', views.PostRetrieveUpdateDestroyAPIView.as_view(), name='post-detail'),
    path('posts/<int:id>/comments/', views.CommentListCreateAPIView.as_view(), name='post-comments'),
]