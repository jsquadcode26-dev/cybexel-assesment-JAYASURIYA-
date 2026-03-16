#!/usr/bin/env python
"""
Fix duplicate SocialApp records in the database.
Run this from the Django shell or as a custom management command.
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp

def fix_socialapp():
    print("=" * 60)
    print("Fixing SocialApp Configuration")
    print("=" * 60)
    
    # List all existing SocialApps
    all_apps = SocialApp.objects.all()
    print(f"\nTotal SocialApp records found: {all_apps.count()}\n")
    
    for i, app in enumerate(all_apps, 1):
        print(f"{i}. Provider: {app.provider}")
        print(f"   Name: {app.name}")
        print(f"   Client ID: {app.client_id[:20]}..." if app.client_id else "   Client ID: (empty)")
        print(f"   Sites: {list(app.sites.all())}\n")
    
    # Get Google apps
    google_apps = SocialApp.objects.filter(provider='google')
    print(f"Google SocialApp records: {google_apps.count()}\n")
    
    if google_apps.count() > 1:
        print("⚠️  Found multiple Google SocialApps - Cleaning up...\n")
        
        # Keep the first one, delete others
        first_app = google_apps.first()
        print(f"Keeping: {first_app.name} (ID: {first_app.id})")
        
        for app in google_apps.exclude(id=first_app.id):
            print(f"Deleting duplicate: {app.name} (ID: {app.id})")
            app.delete()
    
    # Ensure correct Site is linked
    google_app = SocialApp.objects.filter(provider='google').first()
    if google_app:
        print(f"\nConfiguring Google SocialApp...")
        current_site = Site.objects.get_current()
        
        # Clear existing sites
        google_app.sites.clear()
        
        # Add current site
        google_app.sites.add(current_site)
        print(f"✅ Linked to Site: {current_site.domain} (ID: {current_site.id})")
        
        # Verify credentials
        print(f"\nGoogle OAuth Credentials:")
        print(f"  Provider: {google_app.provider}")
        print(f"  Name: {google_app.name}")
        print(f"  Client ID: {google_app.client_id[:30]}..." if google_app.client_id else "  Client ID: (empty)")
        print(f"  Client Secret: {'***' if google_app.secret else '(empty)'}\n")
    
    print("=" * 60)
    print("✅ SocialApp configuration fixed!")
    print("=" * 60)

if __name__ == '__main__':
    fix_socialapp()
