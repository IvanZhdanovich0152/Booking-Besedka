from rest_framework import generics

from .models import Booking, Gazebos, User
from .serializers import GazebosSerializer, UserSerializer, BookingSerializer


class GazeboListAPIView(generics.ListCreateAPIView):
    queryset = Gazebos.objects.all()
    serializer_class = GazebosSerializer

class GazeboDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Gazebos.objects.all()
    serializer_class = GazebosSerializer
    lookup_field = 'pk'


class UserListAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'pk'


class BookingListAPIView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class BookingDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    lookup_field = 'pk'

