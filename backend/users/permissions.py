from rest_framework import permissions
from .models import UserProfile


class IsAdminUser(permissions.BasePermission):
    """
    Permission to allow only admin users.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Try to get or create profile
        try:
            profile = UserProfile.objects.get(user=request.user)
            return profile.role == 'admin'
        except UserProfile.DoesNotExist:
            # Create default customer profile if doesn't exist
            UserProfile.objects.create(user=request.user, role='customer')
            return False


class IsCustomerUser(permissions.BasePermission):
    """
    Permission to allow only non-admin (customer) users.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Try to get or create profile
        try:
            profile = UserProfile.objects.get(user=request.user)
            return profile.role == 'customer'
        except UserProfile.DoesNotExist:
            # Create default customer profile if doesn't exist
            UserProfile.objects.create(user=request.user, role='customer')
            return True


class IsAuthenticatedUser(permissions.BasePermission):
    """
    Permission to allow any authenticated user.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Ensure profile exists
        try:
            UserProfile.objects.get(user=request.user)
        except UserProfile.DoesNotExist:
            UserProfile.objects.create(user=request.user, role='customer')
        
        return True
