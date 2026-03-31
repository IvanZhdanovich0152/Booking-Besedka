from django.db import models

# d0r4k:0152683264Ivan

class Gazebos(models.Model):
    name = models.CharField(max_length=100, help_text='Gazebos name')
    description = models.TextField(help_text='Gazebos description')
    capacity = models.IntegerField(help_text='Gazebos capacity')
    location = models.CharField(max_length=100, help_text='Gazebos location')
    price_per_hour = models.FloatField(help_text='Gazebos price')
    is_active = models.BooleanField(default=True, help_text='Gazebos active')


    class Meta:
        db_table = 'gazebos'
        verbose_name = 'Gazebo'
        verbose_name_plural = 'Gazebos'

        ordering = ('-capacity', 'name')
        unique_together = [['name']]

    def __str__(self):
        return self.name


class User(models.Model):
    full_name = models.CharField(max_length=100, help_text='User full name')
    email = models.EmailField(help_text='User email')
    phone = models.CharField(max_length=20, help_text='User phone')
    password_hash = models.CharField(help_text='User password hash')

    ROLE_CHOICES = (
        ('c', 'Client'),
        ('a', 'Admin')
    )

    role = models.CharField(
        max_length=1,
        choices=ROLE_CHOICES,
        default='c',
        blank=False,
        help_text='User role'
    )

    class Meta:
        db_table = 'user'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

        ordering = ('full_name',)
        unique_together = [['email']]

    def __str__(self):
        return '{} - {} - {}'.format(self.full_name, self.email, self.role)

class Booking(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, help_text='User id')
    gazebo_id = models.ForeignKey(Gazebos, on_delete=models.CASCADE, help_text='Gazebos id')
    start_datetime = models.DateTimeField(help_text='Gazebos start_date')
    end_datetime = models.DateTimeField(help_text='Gazebos end_date')
    total_price = models.FloatField(help_text='Gazebos total_price')
    created_at = models.DateTimeField(auto_now_add=True, help_text='Gazebos created_at')

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    )

    status = models.CharField(
        max_length=9,
        choices=STATUS_CHOICES,
        default='pending',
    )

    class Meta:
        db_table = 'bookings'
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        ordering = ('-end_datetime',)

    def __str__(self):
        return '{} - {} - {}'.format(self.user_id, self.gazebo_id, self.status)


"""
Модели для доп. услуг

class AdditionalServices(models.Model):
    name = models.CharField(max_length=100, help_text='AdditionalServices name')
    price = models.FloatField(help_text='AdditionalServices price')
    
class BookingServices(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, help_text='User id')
    service_id = models.ForeignKey(AdditionalServices, on_delete=models.CASCADE, help_text='AdditionalServices id')
    quantity = models.IntegerField(help_text='AdditionalServices quantity')
    created_at = models.DateTimeField(auto_now_add=True, help_text='AdditionalServices created_at')

Таблица Reviews (Отзывы)
id, user_id, gazebo_id, rating (1-5), comment, created_at.
"""