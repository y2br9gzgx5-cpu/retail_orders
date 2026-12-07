from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.views import APIView
from .models import Order, OrderItem
from catalog.models import ProductInfo
from drf_spectacular.utils import extend_schema
from .emails import send_order_confirmation_email, send_order_invoice_email
from .serializers import OrderSerializer, OrderItemSerializer, ContactSerializer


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
        basket = self.get_object()
        item_id = request.data.get('item_id')

        try:
            item = OrderItem.objects.get(id=item_id, order=basket)
            item.delete()
            return Response({"message": "Товар удален"}, status=status.HTTP_200_OK)
        except OrderItem.DoesNotExist:
            return Response({"error": "Товар не найден в корзине"}, status=status.HTTP_404_NOT_FOUND)

class OrderConfirmView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(request=ContactSerializer, responses={201: None})
    def post(self, request):
        try:
            basket = Order.objects.get(user=request.user, status='basket')
        except Order.DoesNotExist:
            return Response({"error": "Корзина пуста"}, status=status.HTTP_400_BAD_REQUEST)

        if not basket.order_items.exists():
            return Response({"error": "В корзине нет товаров"}, status=status.HTTP_400_BAD_REQUEST)

        contact_data = request.data
        serializer = ContactSerializer(data=contact_data)
        if serializer.is_valid():
            contact = serializer.save(user=request.user)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        basket.status = 'new'
        basket.contact = contact
        basket.save()

        send_order_confirmation_email(basket)
        send_order_invoice_email(basket)

        return Response({"message": "Заказ успешно оформлен!", "order_id": basket.id}, status=status.HTTP_201_CREATED)