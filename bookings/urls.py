from django.urls import path
from . import views


urlpatterns = [
    path('gazebo-list/', views.GazeboListAPIView, name='gazebo-list'),
    path('users/', views.UserListAPIView, name='users-list'),
    path('users/<int:pk>/', views.UserDetailAPIView, name='user-detail'),

    path('bookings-list/', views.BookingListAPIView, name='booking-list'),

    path('bookings/<int:pk>/', views.BookingDetailAPIView, name='booking-detail'),
]