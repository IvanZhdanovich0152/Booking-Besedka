from django.urls import path
from . import views


urlpatterns = [
    path('gazebos-list/', views.GazeboListAPIView.as_view(), name='gazebo-list'),
    path('gazebo-detail/<int:pk>', views.GazeboDetailAPIView.as_view(), name='gazebo-detail'),

    path('users-list/', views.UserListAPIView.as_view(), name='users-list'),
    path('user-detail/<int:pk>', views.UserDetailAPIView.as_view(), name='user-detail'),

    path('bookings-list/', views.BookingListAPIView.as_view(), name='bookings-list'),
    path('booking-detail/<int:pk>', views.BookingDetailAPIView.as_view(), name='booking-detail'),
]