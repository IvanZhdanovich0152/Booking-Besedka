from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter


User_router = DefaultRouter()
User_router.register('users', views.UserViewSet, basename='users')

Gazebo_router = DefaultRouter()
Gazebo_router.register('gazebos', views.GazeboViewSet, basename='gazebos')

Booking_router = DefaultRouter()
Booking_router.register('bookings', views.BookingViewSet, basename='bookings')
urlpatterns = [
    path('', include(Gazebo_router.urls)),

    path('', include(User_router.urls)),

    path('', include(Booking_router.urls)),
]