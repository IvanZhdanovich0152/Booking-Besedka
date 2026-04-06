from django.contrib import admin
from .models import User, Booking,Gazebos


class BookingInline(admin.TabularInline):
    model = Booking

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'phone')
    search_fields = ('email', 'full_name')
    inlines = [BookingInline]

@admin.register(Gazebos)
class GazebosAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'capacity',
        'price_per_hour',
        'location'
    )
    list_filter = ('capacity', 'price_per_hour')
    search_fields = ('name',)
    ordering = ('price_per_hour',)
    inlines = [BookingInline]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'gazebo',
        'total_price',
    )
    list_filter = (
        'created_at',
        'status',
    )