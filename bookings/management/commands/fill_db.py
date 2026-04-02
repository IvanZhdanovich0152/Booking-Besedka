from django.core.management.base import BaseCommand
from bookings.models import Gazebos, Booking, User
from bookings.factories import BookingFactory, UserFactory, GazebosFactory
import random

class Command(BaseCommand):
    help = 'Fill database fake data'
    def handle(self, *args, **options):
        self.stdout.write("Clean Database...")

        Booking.objects.all().delete()
        Gazebos.objects.all().delete()
        User.objects.all().delete()

        self.stdout.write(self.style.SUCCESS("Base is cleared!"))

        self.stdout.write('Generation data ...')

        gazebos = GazebosFactory.create_batch(10)
        users = UserFactory.create_batch(25)

        for _ in range(50):
            BookingFactory.create(
                user=random.choice(users),
                gazebo=random.choice(gazebos),
            )

        self.stdout.write(self.style.SUCCESS('Generation data done!'))