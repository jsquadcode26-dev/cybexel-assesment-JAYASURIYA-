from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from users.models import UserProfile


class Command(BaseCommand):
    help = 'Create missing user profiles for existing users'

    def handle(self, *args, **options):
        users_without_profiles = User.objects.filter(profile__isnull=True)
        count = 0

        for user in users_without_profiles:
            # Check if the user already has a profile (race condition check)
            if not UserProfile.objects.filter(user=user).exists():
                UserProfile.objects.create(user=user, role='customer')
                count += 1
                self.stdout.write(f'Created profile for user: {user.username}')

        if count == 0:
            self.stdout.write(self.style.SUCCESS('All users already have profiles!'))
        else:
            self.stdout.write(self.style.SUCCESS(f'\n✅ Created {count} missing profiles!\n'))
