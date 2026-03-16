"""
Custom adapter for allauth to handle OAuth redirects properly.
"""

from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.conf import settings
from django.http import HttpResponseRedirect


class CustomAccountAdapter(DefaultAccountAdapter):
    """Custom account adapter to redirect to React frontend after login."""
    
    def get_login_redirect_url(self, request):
        """
        Redirect to OAuth callback endpoint after successful login.
        """
        # For social logins, redirect to callback that will issue JWT
        if request.path.startswith('/accounts/google/'):
            return 'http://localhost:8000/api/oauth-callback'
        # For regular logins, redirect to React dashboard
        return 'http://localhost:3000/dashboard'


class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    """Custom social account adapter for OAuth providers."""
    
    def get_login_redirect_url(self, request, sociallogin):
        """
        Redirect to OAuth callback endpoint after successful Google OAuth.
        The callback will generate JWT tokens and redirect to React frontend.
        """
        # Redirect to callback endpoint that generates JWT tokens
        return 'http://localhost:8000/api/oauth-callback'
    
    def pre_social_login(self, request, sociallogin):
        """
        Handle pre-login logic for social accounts.
        """
        # If user already exists, log them in
        if sociallogin.is_existing:
            return
        
        # New user - auto signup is enabled in settings
        return
