# update_products_for_deals.py
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from apps.shop.models import Product

# Add compare prices for discounts
products_to_update = [
    {'name': 'iPhone 15', 'compare_price': 1199, 'total_sold': 150},
    {'name': 'Samsung Galaxy', 'compare_price': 1099, 'total_sold': 120},
    {'name': 'Sony Headphones', 'compare_price': 349, 'total_sold': 200},
    {'name': 'Running Shoes', 'compare_price': 129, 'total_sold': 300},
    {'name': 'Atomic Habits', 'compare_price': 29, 'total_sold': 500},
]

for data in products_to_update:
    try:
        product = Product.objects.get(name=data['name'])
        product.compare_price = data['compare_price']
        product.total_sold = data['total_sold']
        product.save()
        print(f"Updated: {product.name}")
    except Product.DoesNotExist:
        print(f"Product not found: {data['name']}")