from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BasketViewSet, OrderConfirmView

router = DefaultRouter()
router.register(r'basket', BasketViewSet, basename='basket')

urlpatterns = [
    path('', include(router.urls)),
    path('confirm/', OrderConfirmView.as_view(), name='order-confirm'),
]
