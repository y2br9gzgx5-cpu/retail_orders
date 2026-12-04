from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Shop(models.Model):
    name = models.CharField("Название магазина", max_length=100)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='shop', null=True, blank=True)
    state = models.BooleanField("Приём заказов", default=True)

    class Meta:
        verbose_name = "Магазин"
        verbose_name_plural = "Магазины"

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField("Название категории", max_length=100)
    shops = models.ManyToManyField(Shop, related_name='categories', blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField("Название товара", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return self.name


class ProductParameter(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='parameters')
    name = models.CharField("Название характеристики", max_length=100)
    value = models.CharField("Значение", max_length=255)

    class Meta:
        verbose_name = "Характеристика товара"
        verbose_name_plural = "Характеристики товаров"

    def __str__(self):
        return f"{self.name}: {self.value}"


class ProductInfo(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_infos')
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name='product_infos')
    name = models.CharField("Название (у поставщика)", max_length=255)
    quantity = models.PositiveIntegerField("Количество", default=0)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    price_rrc = models.DecimalField("Рекомендуемая розничная цена", max_digits=10, decimal_places=2)
    external_id = models.PositiveIntegerField("ID товара у поставщика", null=True, blank=True)
    model = models.CharField("Модель", max_length=100, blank=True)

    class Meta:
        verbose_name = "Информация о товаре (прайс)"
        verbose_name_plural = "Информация о товарах (прайсы)"

    def __str__(self):
        return f"{self.product.name} ({self.shop.name}) - {self.price} руб."