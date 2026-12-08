from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ShopOrderViewSet, ShopStateView

router = DefaultRouter()
router.register(r'orders', ShopOrderViewSet, basename='shop-orders')

urlpatterns = [
    path('', include(router.urls)),
    path('state/', ShopStateView.as_view(), name='shop-state'),
]