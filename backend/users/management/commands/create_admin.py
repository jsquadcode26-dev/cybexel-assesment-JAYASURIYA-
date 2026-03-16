from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from users.models import UserProfile
import secrets
import string


class Command(BaseCommand):
    help = 'Create an admin user with secure random password'

    def handle(self, *args, **options):
        # Check if admin already exists
        admin_profile = UserProfile.objects.filter(role='admin').first()
        
        if admin_profile:
            self.stdout.write(
                self.style.WARNING(f'Admin user already exists: {admin_profile.user.username} ({admin_profile.user.email})')
            )
            return
        
        # Generate random password
        password_chars = string.ascii_letters + string.digits + "!@#$%"
        password = ''.join(secrets.choice(password_chars) for _ in range(16))
        
        # Create admin user
        username = 'admin'
        email = 'admin@productdashboard.com'
        
        # Check if username exists
        if User.objects.filter(username=username).exists():
            username = f'admin_{secrets.token_hex(4)}'
        
        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(user=user, role='admin')
        
        self.stdout.write(self.style.SUCCESS('\n✅ Admin User Created Successfully!\n'))
        self.stdout.write(f'📧 Email: {email}')
        self.stdout.write(f'👤 Username: {username}')
        self.stdout.write(f'🔐 Password: {password}')
        self.stdout.write(self.style.SUCCESS('\n⚠️  Save these credentials somewhere safe!\n'))
