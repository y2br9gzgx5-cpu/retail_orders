from rest_framework import serializers
from orders.models import Order
from catalog.models import Shop

class ShopOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'status', 'created_at', 'contact', 'total_with_delivery']

class ShopStateSerializer(serializers.Serializer):
    state = serializers.BooleanField()
    status = serializers.CharField(required=False)