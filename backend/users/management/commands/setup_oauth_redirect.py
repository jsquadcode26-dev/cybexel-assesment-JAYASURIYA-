from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from django.conf import settings
import sys


class Command(BaseCommand):
    help = 'Setup OAuth redirect URI for Google OAuth'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('\n' + '='*70))
        self.stdout.write(self.style.SUCCESS('Google OAuth Redirect URI Setup'))
        self.stdout.write(self.style.SUCCESS('='*70 + '\n'))

        # Get current site configuration
        site_protocol = getattr(settings, 'SITE_PROTOCOL', 'http')
        site_domain = getattr(settings, 'SITE_DOMAIN', 'localhost:8000')
        
        # Build the callback URL
        callback_url = f'{site_protocol}://{site_domain}/accounts/google/login/callback/'
        
        self.stdout.write(self.style.WARNING('📋 IMPORTANT: Add this Redirect URI to Google Cloud Console:'))
        self.stdout.write(self.style.SUCCESS('\n' + callback_url + '\n'))
        
        # Try to update Django Site framework
        try:
            site = Site.objects.get(pk=settings.SITE_ID)
            current_domain = site.domain
            current_name = site.name
            
            self.stdout.write(self.style.SUCCESS(f'Current Site Configuration:'))
            self.stdout.write(f'  Domain: {current_domain}')
            self.stdout.write(f'  Name: {current_name}\n')
            
            # Check if domain matches
            expected_domain = site_domain
            if current_domain != expected_domain:
                self.stdout.write(self.style.WARNING(f'⚠️  Domain mismatch detected!'))
                self.stdout.write(f'  Current: {current_domain}')
                self.stdout.write(f'  Expected: {expected_domain}\n')
                
                # Offer to update
                response = input('Update Site domain? (y/n): ').strip().lower()
                if response == 'y':
                    site.domain = expected_domain
                    site.name = f'Django E-Commerce ({expected_domain})'
                    site.save()
                    self.stdout.write(self.style.SUCCESS(f'✅ Updated Site domain to: {expected_domain}\n'))
            else:
                self.stdout.write(self.style.SUCCESS(f'✅ Site domain is correct: {current_domain}\n'))
                
        except Site.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'❌ Site with ID {settings.SITE_ID} does not exist!'))
            self.stdout.write('Create it with: python manage.py shell\n')
            self.stdout.write('>>> from django.contrib.sites.models import Site')
            self.stdout.write(f'>>> Site.objects.create(id=1, domain="{site_domain}", name="Django E-Commerce")\n')
            sys.exit(1)

        # Show Google OAuth settings
        self.stdout.write(self.style.SUCCESS('Google OAuth Configuration from .env:'))
        client_id = getattr(settings, 'SOCIALACCOUNT_PROVIDERS', {}).get('google', {}).get('APP', {}).get('client_id', '')
        if client_id:
            self.stdout.write(f'  ✅ Client ID: {client_id[:30]}...')
        else:
            self.stdout.write(self.style.ERROR('  ❌ Client ID not found in settings!'))
        
        client_secret = getattr(settings, 'SOCIALACCOUNT_PROVIDERS', {}).get('google', {}).get('APP', {}).get('secret', '')
        if client_secret:
            self.stdout.write(f'  ✅ Client Secret: {"*" * 20} (hidden for security)')
        else:
            self.stdout.write(self.style.ERROR('  ❌ Client Secret not found in settings!'))

        # Show steps to add redirect URI
        self.stdout.write(self.style.SUCCESS('\n' + '='*70))
        self.stdout.write(self.style.SUCCESS('Steps to Configure Google OAuth:'))
        self.stdout.write(self.style.SUCCESS('='*70 + '\n'))

        steps = [
            ('1', 'Go to https://console.cloud.google.com/apis/credentials'),
            ('2', 'Find your OAuth 2.0 Client ID (Web application)'),
            ('3', 'Click on it to edit'),
            ('4', 'Find "Authorized redirect URIs" section'),
            ('5', f'Click "+ ADD URI" and paste: {callback_url}'),
            ('6', 'Click "Save"'),
            ('7', 'Restart Django: pkill -f "manage.py runserver"'),
            ('8', 'Run server: python manage.py runserver'),
            ('9', 'Test: http://localhost:3000 → "Continue with Google"'),
        ]

        for step_num, step_text in steps:
            self.stdout.write(f'  {step_num}. {step_text}')

        self.stdout.write(self.style.SUCCESS('\n' + '='*70 + '\n'))

        self.stdout.write(self.style.SUCCESS('✅ Configuration complete! Now add the Redirect URI above to Google Cloud Console.\n'))
