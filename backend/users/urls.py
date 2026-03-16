from django.urls import path

from .views import login_view, logout_view, me_view, register_view, oauth_callback_view, get_tokens_view

urlpatterns = [
    path('register', register_view, name='register'),
    path('login', login_view, name='login'),
    path('logout', logout_view, name='logout'),
    path('me', me_view, name='me'),
    path('get-tokens', get_tokens_view, name='get-tokens'),
    path('oauth-callback', oauth_callback_view, name='oauth-callback'),
]
