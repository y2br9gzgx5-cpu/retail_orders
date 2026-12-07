from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from .models import Order, OrderItem
from catalog.models import ProductInfo
from .serializers import OrderSerializer, OrderItemSerializer


class BasketViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user, status='basket')

    def get_object(self):
        basket, _ = Order.objects.get_or_create(user=self.request.user, status='basket')
        return basket

    def list(self, request, *args, **kwargs):
        basket = self.get_object()
        serializer = self.get_serializer(basket)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def add_item(self, request):
        """Добавление товара в корзину"""
        basket = self.get_object()
        product_info_id = request.data.get('product_info_id')
        quantity = int(request.data.get('quantity', 1))

        try:
            product_info = ProductInfo.objects.get(id=product_info_id)
        except ProductInfo.DoesNotExist:
            return Response({"error": "Товар не найден"}, status=status.HTTP_404_NOT_FOUND)
        item, created = OrderItem.objects.get_or_create(
            order=basket,
            product_info=product_info,
            defaults={'price': product_info.price, 'shop': product_info.shop, 'quantity': quantity}
        )

        if not created:
            item.quantity += quantity
            item.save()

        return Response({"message": "Товар добавлен в корзину"}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'])
    def remove_item(self, request):
        """Удаление товара из корзины"""
        basket = self.get_object()
        item_id = request.data.get('item_id')

        try:
            item = OrderItem.objects.get(id=item_id, order=basket)
            item.delete()
            return Response({"message": "Товар удален"}, status=status.HTTP_200_OK)
        except OrderItem.DoesNotExist:
            return Response({"error": "Товар не найден в корзине"}, status=status.HTTP_404_NOT_FOUND)
        