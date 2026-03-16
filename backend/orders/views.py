from rest_framework import permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from users.permissions import IsCustomerUser

from cart.models import CartItem

from .models import Order
from .serializers import OrderSerializer


@api_view(['POST'])
@permission_classes([IsCustomerUser])
def checkout_view(request):
	cart_items = CartItem.objects.filter(user=request.user)
	if not cart_items.exists():
		return Response({'detail': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

	total_price = sum(item.product.price * item.quantity for item in cart_items)

	order = Order.objects.create(
		user=request.user,
		total_price=total_price,
		status='completed',
	)

	cart_items.delete()
	return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsCustomerUser])
def orders_list_view(request):
	orders = Order.objects.filter(user=request.user).order_by('-created_at')
	serializer = OrderSerializer(orders, many=True)
	return Response(serializer.data)
