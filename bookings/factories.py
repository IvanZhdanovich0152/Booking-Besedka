import factory
from factory.django import DjangoModelFactory
from bookings.models import Booking, Gazebos, User
from django.utils import timezone
from datetime import timedelta
import random

class UserFactory(DjangoModelFactory):
    class Meta:
        model = User

    full_name = factory.Faker("name", locale="en_US")
    email = factory.Faker("email")
    phone = factory.Faker("phone_number")


class GazebosFactory(DjangoModelFactory):
    class Meta:
        model = Gazebos

    name = factory.sequence(lambda n: f"Gazebos #{n}")
    capacity = factory.sequence(lambda _: random.randint(4, 20))
    description = factory.Faker("text")
    location = factory.Sequence(lambda n: f"Location #{n}")
    price_per_hour = factory.LazyAttribute(lambda _: random.randint(5, 15))



class BookingFactory(DjangoModelFactory):
    class Meta:
        model = Booking

    user = factory.SubFactory(UserFactory)
    gazebo = factory.SubFactory(GazebosFactory)

    start_datetime = factory.Faker(
        'date_time_between',
        start_date=timezone.now(),
        end_date="+10d",
        tzinfo=timezone.get_current_timezone()
    )

    class Params:
        hours_count = factory.LazyAttribute(lambda _: random.randint(2, 8))


    @factory.lazy_attribute
    def end_datetime(self):
        return self.start_datetime + timedelta(hours=self.hours_count)

    @factory.lazy_attribute
    def total_price(self):
        return self.gazebo.price_per_hour * self.hours_count