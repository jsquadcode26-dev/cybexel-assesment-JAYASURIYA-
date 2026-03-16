"""
Diagnostic middleware to capture the MultipleObjectsReturned error
and log the exact queries causing it.
"""

from django.db import connection
from django.db.models.signals import pre_delete, post_save
from allauth.socialaccount.models import SocialApp
import logging

logger = logging.getLogger(__name__)


class GoogleOAuthDiagnosticMiddleware:
    """Diagnostic middleware for Google OAuth issues"""
    
    def __init__(self, get_response):
        self.get_response = get_response
        self._log_socialapp_state()
    
    def _log_socialapp_state(self):
        """Log current SocialApp state on startup"""
        try:
            google_apps = SocialApp.objects.filter(provider='google')
            count = google_apps.count()
            logger.warning(f"[OAUTH_DIAG] SocialApp Google count: {count}")
            for app in google_apps:
                logger.warning(f"[OAUTH_DIAG]   - ID: {app.id}, Sites: {list(app.sites.all())}")
        except Exception as e:
            logger.error(f"[OAUTH_DIAG] Error logging SocialApp state: {e}")
    
    def __call__(self, request):
        # Check if this is a Google OAuth request
        if '/accounts/google/login/' in request.path:
            logger.warning(f"[OAUTH_DIAG] Processing Google OAuth request")
            logger.warning(f"[OAUTH_DIAG] Request host: {request.META.get('HTTP_HOST')}")
            
            # Log current SocialApp state
            try:
                google_apps = SocialApp.objects.filter(provider='google')
                logger.warning(f"[OAUTH_DIAG] Current Google SocialApps: {google_apps.count()}")
            except Exception as e:
                logger.error(f"[OAUTH_DIAG] Error counting apps: {e}")
        
        try:
            response = self.get_response(request)
        except Exception as e:
            if 'MultipleObjectsReturned' in str(type(e)):
                logger.error(f"[OAUTH_DIAG] MultipleObjectsReturned caught!")
                logger.error(f"[OAUTH_DIAG] Error: {e}")
                
                # Log database state
                google_apps = SocialApp.objects.filter(provider='google')
                logger.error(f"[OAUTH_DIAG] Google SocialApps in DB: {google_apps.count()}")
                
                # Raise it back
            raise
        
        return response
