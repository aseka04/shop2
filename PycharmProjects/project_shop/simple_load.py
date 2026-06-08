import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.shop.models import Category, Product
from apps.accounts.models import User, VendorProfile

User = get_user_model()

print("Loading data...")

# Create vendor if not exists
vendor_user, created = User.objects.get_or_create(
    username='vendor',
    defaults={
        'email': 'vendor@eshop.com',
        'user_type': 'vendor',
        'is_active': True
    }
)
if created:
    vendor_user.set_password('vendor123')
    vendor_user.save()
    print("✓ Created vendor user")

vendor, created = VendorProfile.objects.get_or_create(
    user=vendor_user,
    defaults={
        'store_name': 'E-Shop Store',
        'store_slug': 'eshop',
        'description': 'Your trusted online store',
        'is_verified': True,
        'is_active': True
    }
)
print("✓ Vendor ready")

# Create categories
categories_data = {
    'Electronics': 'Latest gadgets and electronics',
    'Clothing': 'Fashionable clothing',
    'Shoes': 'Comfortable footwear',
    'Books': 'Best selling books',
    'Home & Living': 'Home decor',
    'Sports': 'Sports equipment',
}

categories = {}
for name, desc in categories_data.items():
    cat, created = Category.objects.get_or_create(
        slug=name.lower(),
        defaults={
            'name': name,
            'description': desc,
            'is_active': True
        }
    )
    categories[name] = cat
    print(f"✓ Category: {name}")

# Create products
products_data = [
    # Electronics
    {'name': 'iPhone 15', 'category': 'Electronics', 'price': 999, 'stock': 50, 'featured': True},
    {'name': 'Samsung Galaxy', 'category': 'Electronics', 'price': 899, 'stock': 45, 'featured': True},
    {'name': 'Sony Headphones', 'category': 'Electronics', 'price': 299, 'stock': 100},

    # Clothing
    {'name': 'Cotton T-Shirt', 'category': 'Clothing', 'price': 25, 'stock': 200, 'best_seller': True},
    {'name': 'Slim Jeans', 'category': 'Clothing', 'price': 60, 'stock': 150},
    {'name': 'Winter Jacket', 'category': 'Clothing', 'price': 130, 'stock': 80},

    # Shoes
    {'name': 'Running Shoes', 'category': 'Shoes', 'price': 90, 'stock': 120, 'best_seller': True},
    {'name': 'Casual Sneakers', 'category': 'Shoes', 'price': 70, 'stock': 180},
    {'name': 'Formal Shoes', 'category': 'Shoes', 'price': 120, 'stock': 60},

    # Books
    {'name': 'Atomic Habits', 'category': 'Books', 'price': 20, 'stock': 250, 'best_seller': True},
    {'name': 'Python Crash Course', 'category': 'Books', 'price': 40, 'stock': 150},

    # Home
    {'name': 'Floor Lamp', 'category': 'Home & Living', 'price': 80, 'stock': 50},
    {'name': 'Decorative Pillows', 'category': 'Home & Living', 'price': 30, 'stock': 150},

    # Sports
    {'name': 'Yoga Mat', 'category': 'Sports', 'price': 35, 'stock': 100},
    {'name': 'Dumbbell Set', 'category': 'Sports', 'price': 150, 'stock': 40, 'featured': True},
]

count = 0
for prod in products_data:
    cat = categories[prod['category']]
    product, created = Product.objects.get_or_create(
        name=prod['name'],
        defaults={
            'slug': prod['name'].lower().replace(' ', '-'),
            'category': cat,
            'vendor': vendor,
            'price': prod['price'],
            'stock': prod['stock'],
            'description': f'High quality {prod["name"]}',
            'short_description': f'Best {prod["name"]}',
            'available': True,
            'featured': prod.get('featured', False),
            'best_seller': prod.get('best_seller', False),
        }
    )
    if created:
        count += 1
        print(f"✓ Product: {product.name}")

print(f"\n✅ Loaded {count} products")
print(f"\n🌐 Visit: http://127.0.0.1:8000/")
print("Login: username=vendor, password=vendor123")