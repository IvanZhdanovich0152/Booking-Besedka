from rest_framework import serializers
from .models import Gazebos, User, Booking


class GazebosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gazebos
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('full_name', 'email')

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

    def validate(self, data):
        start_time = data['start_time']
        end_time = data['end_time']
        if end_time <= start_time:
            raise serializers.ValidationError('End time must be after start time')
        return data