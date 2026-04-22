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
    start_datetime = serializers.DateTimeField(allow_null=True, required=False)
    end_datetime = serializers.DateTimeField(allow_null=True, required=False)

    class Meta:
        model = Booking
        fields = "__all__"

    def validate(self, data):
        start_datetime = data.get("start_datetime")
        end_datetime = data.get("end_datetime")

        if start_datetime and end_datetime and end_datetime <= start_datetime:
            raise serializers.ValidationError("End time must be after start time")
        return data