from django.db import models
from django.contrib.auth.models import User


class Order(models.Model):
	STATUS_CHOICES = (
		('completed', 'Completed'),
		('pending', 'Pending'),
	)

	user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
	total_price = models.DecimalField(max_digits=10, decimal_places=2)
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f'Order #{self.id} - {self.user.username}'
