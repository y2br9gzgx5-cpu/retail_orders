from rest_framework import serializers
from .models import Order, OrderItem, Contact
from catalog.serializers import ProductInfoSerializer


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['id', 'city', 'street', 'house', 'structure', 'building', 'apartment', 'phone']


class OrderItemSerializer(serializers.ModelSerializer):
    product_info = ProductInfoSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product_info', 'quantity', 'price', 'sum']


class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(many=True, read_only=True)
    total_sum = serializers.ReadOnlyField()
    delivery_cost = serializers.ReadOnlyField()
    total_with_delivery = serializers.ReadOnlyField()

    class Meta:
        model = Order
        fields = ['id', 'status', 'created_at', 'order_items', 'total_sum', 'delivery_cost', 'total_with_delivery']
