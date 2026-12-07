from rest_framework import serializers
from .models import Category, Product, ProductInfo, ProductParameter, Shop

class ShopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shop
        fields = ['id', 'name', 'state']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class ProductParameterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductParameter
        fields = ['name', 'value']

class ProductInfoSerializer(serializers.ModelSerializer):
    shop = ShopSerializer(read_only=True)
    # Параметры из самого товара
    parameters = ProductParameterSerializer(many=True, read_only=True, source='product.parameters')

    class Meta:
        model = ProductInfo
        fields = ['id', 'name', 'price', 'price_rrc', 'quantity', 'shop', 'parameters']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    product_infos = ProductInfoSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'category', 'product_infos']