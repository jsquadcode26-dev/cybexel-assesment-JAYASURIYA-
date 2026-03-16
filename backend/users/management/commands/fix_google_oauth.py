"""
Django management command to verify and fix Google OAuth configuration.
Place this file in: backend/users/management/commands/fix_google_oauth.py

Usage: python manage.py fix_google_oauth
"""

from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp
import os


class Command(BaseCommand):
    help = 'Fix and verify Google OAuth SocialApp configuration'

    def handle(self, *args, **options):
        self.stdout.write('\n' + '='*70)
        self.stdout.write(self.style.SUCCESS('Google OAuth Configuration Fixer'))
        self.stdout.write('='*70)

        # Get environment variables
        client_id = os.getenv('GOOGLE_CLIENT_ID', '')
        client_secret = os.getenv('GOOGLE_CLIENT_SECRET', '')

        if not client_id or not client_secret:
            self.stdout.write(self.style.WARNING(
                '\n⚠️  Google credentials not found in .env file'
            ))
            self.stdout.write('   Please set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET')
            return

        self.stdout.write('\n📍 Step 1: Check for duplicate SocialApp records...')

        # Delete all duplicate Google apps except one
        google_apps = SocialApp.objects.filter(provider='google').order_by('id')
        
        if google_apps.count() > 1:
            self.stdout.write(self.style.WARNING(
                f'   Found {google_apps.count()} Google apps. Removing duplicates...'
            ))
            
            # Keep ID 1, delete others
            for app in google_apps.exclude(id=google_apps.first().id):
                self.stdout.write(f'   Deleting app ID: {app.id}')
                app.delete()
        elif google_apps.count() == 1:
            self.stdout.write(self.style.SUCCESS('   ✓ Single Google app found'))
        else:
            self.stdout.write(self.style.WARNING(
                '   No Google app found. Creating one...'
            ))
            site = Site.objects.get_current()
            app = SocialApp.objects.create(
                provider='google',
                name='Google OAuth',
                client_id=client_id,
                secret=client_secret,
            )
            app.sites.add(site)
            self.stdout.write(self.style.SUCCESS('   ✓ Google app created'))

        self.stdout.write('\n📍 Step 2: Verify credentials...')

        google_app = SocialApp.objects.get(provider='google')
        
        # Update credentials if they changed
        if google_app.client_id != client_id or google_app.secret != client_secret:
            self.stdout.write('   Updating credentials...')
            google_app.client_id = client_id
            google_app.secret = client_secret
            google_app.save()
            self.stdout.write(self.style.SUCCESS('   ✓ Credentials updated'))
        else:
            self.stdout.write(self.style.SUCCESS('   ✓ Credentials verified'))

        self.stdout.write('\n📍 Step 3: Verify site configuration...')

        current_site = Site.objects.get_current()
        
        # Ensure the app is linked to current site
        if not google_app.sites.filter(id=current_site.id).exists():
            self.stdout.write(f'   Linking to site: {current_site.domain}')
            google_app.sites.clear()
            google_app.sites.add(current_site)
            self.stdout.write(self.style.SUCCESS('   ✓ Site linked'))
        else:
            self.stdout.write(self.style.SUCCESS(
                f'   ✓ Linked to site: {current_site.domain}'
            ))

        self.stdout.write('\n📋 Final Configuration:')
        self.stdout.write(f'   Provider: {google_app.provider}')
        self.stdout.write(f'   Name: {google_app.name}')
        self.stdout.write(f'   Client ID: {google_app.client_id[:30]}...')
        self.stdout.write(f'   Client Secret: {"***" if google_app.secret else "(empty)"}')
        self.stdout.write(f'   Sites: {", ".join([s.domain for s in google_app.sites.all()])}')

        self.stdout.write('\n' + '='*70)
        self.stdout.write(self.style.SUCCESS('✅ Google OAuth configuration is ready!'))
        self.stdout.write('='*70 + '\n')
