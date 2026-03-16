from rest_framework import permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from users.permissions import IsCustomerUser

from products.models import Product

from .models import CartItem
from .serializers import CartItemSerializer


@api_view(['POST'])
@permission_classes([IsCustomerUser])
def add_to_cart_view(request):
	product_id = request.data.get('product_id')
	quantity = int(request.data.get('quantity', 1))

	if quantity < 1:
		return Response({'detail': 'Quantity must be at least 1'}, status=status.HTTP_400_BAD_REQUEST)

	try:
		product = Product.objects.get(id=product_id)
	except Product.DoesNotExist:
		return Response({'detail': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

	cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
	if not created:
		cart_item.quantity += quantity
	else:
		cart_item.quantity = quantity
	cart_item.save()

	return Response(CartItemSerializer(cart_item).data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsCustomerUser])
def list_cart_view(request):
	items = CartItem.objects.filter(user=request.user).order_by('-added_at')
	serializer = CartItemSerializer(items, many=True)
	total = sum(item.product.price * item.quantity for item in items)
	return Response({'items': serializer.data, 'total': total})


@api_view(['DELETE'])
@permission_classes([IsCustomerUser])
def remove_from_cart_view(request):
	cart_item_id = request.data.get('cart_item_id')
	if not cart_item_id:
		return Response({'detail': 'cart_item_id is required'}, status=status.HTTP_400_BAD_REQUEST)

	try:
		cart_item = CartItem.objects.get(id=cart_item_id, user=request.user)
	except CartItem.DoesNotExist:
		return Response({'detail': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)

	cart_item.delete()
	return Response({'detail': 'Item removed from cart'})
