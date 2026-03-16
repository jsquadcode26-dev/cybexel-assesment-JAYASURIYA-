from rest_framework import generics, permissions
from users.permissions import IsAdminUser

from .models import Product
from .serializers import ProductSerializer


class ProductListCreateView(generics.ListCreateAPIView):
	queryset = Product.objects.all().order_by('-created_at')
	serializer_class = ProductSerializer

	def get_permissions(self):
		if self.request.method == 'GET':
			return [permissions.AllowAny()]
		# Only admin can create products
		return [IsAdminUser()]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
	queryset = Product.objects.all()
	serializer_class = ProductSerializer

	def get_permissions(self):
		if self.request.method == 'GET':
			return [permissions.AllowAny()]
		# Only admin can update/delete products
		return [IsAdminUser()]
