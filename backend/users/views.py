from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views.decorators.http import require_http_methods
from rest_framework import permissions, status
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import RegisterSerializer, UserSerializer


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_view(request):
	serializer = RegisterSerializer(data=request.data)
	serializer.is_valid(raise_exception=True)
	user = serializer.save()
	return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
	identifier = (request.data.get('username') or request.data.get('email') or '').strip()
	password = request.data.get('password')

	if not identifier or not password:
		return Response({'detail': 'Username/email and password are required'}, status=status.HTTP_400_BAD_REQUEST)

	username = identifier
	if '@' in identifier:
		matched_user = User.objects.filter(email__iexact=identifier).first()
		if matched_user:
			username = matched_user.username

	user = authenticate(username=username, password=password)
	if not user:
		matched_user = User.objects.filter(username__iexact=identifier).first()
		if matched_user:
			user = authenticate(username=matched_user.username, password=password)

	if not user:
		return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

	refresh = RefreshToken.for_user(user)
	return Response(
		{
			'refresh': str(refresh),
			'access': str(refresh.access_token),
			'user': UserSerializer(user).data,
		}
	)


@api_view(['POST'])
def logout_view(request):
	refresh_token = request.data.get('refresh')
	if not refresh_token:
		return Response({'detail': 'Refresh token required'}, status=status.HTTP_400_BAD_REQUEST)

	try:
		token = RefreshToken(refresh_token)
		token.blacklist()
	except Exception:
		return Response({'detail': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)

	return Response({'detail': 'Logged out successfully'})


@api_view(['GET'])
def me_view(request):
	return Response(UserSerializer(request.user).data)


@api_view(['GET'])
@authentication_classes([SessionAuthentication])
@permission_classes([permissions.IsAuthenticated])
def get_tokens_view(request):
	"""
	Get JWT tokens for authenticated session user.
	Used after OAuth login to get tokens for API authentication.
	"""
	try:
		if not request.user or not request.user.is_authenticated:
			return Response(
				{'detail': 'User not authenticated'},
				status=status.HTTP_401_UNAUTHORIZED
			)
		
		refresh = RefreshToken.for_user(request.user)
		return Response({
			'refresh': str(refresh),
			'access': str(refresh.access_token),
			'user': UserSerializer(request.user).data,
		})
	except Exception as e:
		import traceback
		traceback.print_exc()
		return Response(
			{'detail': f'Failed to generate tokens: {str(e)}'},
			status=status.HTTP_400_BAD_REQUEST
		)


@require_http_methods(["GET"])
def oauth_callback_view(request):
	"""
	OAuth callback view that redirects to frontend.
	Frontend will call get-tokens endpoint to retrieve JWT tokens.
	"""
	if not request.user.is_authenticated:
		return HttpResponseRedirect('http://localhost:3000/login')
	
	# Redirect to a page that will fetch tokens via API
	return HttpResponseRedirect('http://localhost:3000/oauth-callback')


