import os
import yaml
from django.core.management.base import BaseCommand
from catalog.models import Shop, Category, Product, ProductParameter, ProductInfo


class Command(BaseCommand):
    help = 'Импорт товаров из YAML файла'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Путь к YAML файлу')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file_path']

        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f'Файл {file_path} не найден!'))
            return

        with open(file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)

        # 1. Магазин
        shop_name = data.get('shop')
        shop, _ = Shop.objects.get_or_create(name=shop_name)
        self.stdout.write(self.style.SUCCESS(f'Магазин "{shop.name}" готов.'))

        # 2. Категории
        for category_data in data.get('categories', []):
            category, _ = Category.objects.get_or_create(
                id=category_data['id'],
                defaults={'name': category_data['name']}
            )
            category.shops.add(shop)
            self.stdout.write(self.style.SUCCESS(f'Категория "{category.name}" добавлена.'))

        # 3. Товары
        for item in data.get('goods', []):
            category = Category.objects.get(id=item['category'])

            product, _ = Product.objects.get_or_create(
                name=item['name'],
                category=category
            )

            for param_name, param_value in item.get('parameters', {}).items():
                ProductParameter.objects.update_or_create(
                    product=product,
                    name=param_name,
                    defaults={'value': param_value}
                )

            product_info, created = ProductInfo.objects.update_or_create(
                external_id=item['id'],
                shop=shop,
                defaults={
                    'product': product,
                    'name': item['name'],
                    'quantity': item['quantity'],
                    'price': item['price'],
                    'price_rrc': item['price_rrc'],
                    'model': item.get('model', ''),
                }
            )

            action = "создан" if created else "обновлен"
            self.stdout.write(self.style.SUCCESS(f'Товар "{product.name}" {action} в магазине "{shop.name}".'))

        self.stdout.write(self.style.SUCCESS('Импорт успешно завершен!'))