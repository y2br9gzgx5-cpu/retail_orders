from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.views import APIView
from orders.models import Order
from catalog.models import Shop
from .serializers import ShopOrderSerializer, ShopStateSerializer
from drf_spectacular.utils import extend_schema


class ShopOrderViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ShopOrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        try:
            shop = self.request.user.shop
            return Order.objects.filter(order_items__shop=shop).distinct()
        except Shop.DoesNotExist:
            return Order.objects.none()

    @extend_schema(request=ShopStateSerializer)
    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        order = self.get_object()
        new_status = request.data.get('status')

        if new_status not in dict(Order.STATUS_CHOICES):
            return Response({"error": "Неверный статус"}, status=status.HTTP_400_BAD_REQUEST)

        order.status = new_status
        order.save()

        return Response({"message": f"Статус заказа изменен на {order.get_status_display()}"})


class ShopStateView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(request=ShopStateSerializer)
    def post(self, request):
        try:
            shop = request.user.shop
        except Shop.DoesNotExist:
            return Response({"error": "У вас нет магазина"}, status=status.HTTP_403_FORBIDDEN)

        state = request.data.get('state')
        if state is not None:
            shop.state = state
            shop.save()
            status_text = "включен" if state else "отключен"
            return Response({"message": f"Прием заказов {status_text}"})
        return Response({"error": "Поле state обязательно"}, status=status.HTTP_400_BAD_REQUEST)