import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.shop.models import Category, Product

User = get_user_model()

print("Loading data into database...")

# Create admin user
admin_user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'email': 'admin@example.com',
        'is_staff': True,
        'is_superuser': True
    }
)
if created:
    admin_user.set_password('admin123')
    admin_user.save()
    print("✓ Created admin user (password: admin123)")

# Create regular user
regular_user, created = User.objects.get_or_create(
    username='customer',
    defaults={
        'email': 'customer@example.com'
    }
)
if created:
    regular_user.set_password('customer123')
    regular_user.save()
    print("✓ Created customer user (password: customer123)")

# Create vendor user
vendor_user, created = User.objects.get_or_create(
    username='vendor',
    defaults={
        'email': 'vendor@example.com'
    }
)
if created:
    vendor_user.set_password('vendor123')
    vendor_user.save()
    print("✓ Created vendor user (password: vendor123)")

# Create categories
categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Sports']
category_objects = {}

for cat_name in categories:
    category, created = Category.objects.get_or_create(
        name=cat_name,
        defaults={
            'slug': cat_name.lower(),
            'description': f'Best {cat_name} products',
            'is_active': True
        }
    )
    category_objects[cat_name] = category
    print(f"✓ Category: {cat_name}")

# Create a test vendor profile (if VendorProfile model exists)
try:
    from apps.accounts.models import VendorProfile

    vendor_profile, created = VendorProfile.objects.get_or_create(
        user=vendor_user,
        defaults={
            'store_name': 'Test Store',
            'store_slug': 'test-store',
            'description': 'Test store description',
            'is_verified': True,
            'is_active': True
        }
    )
    print("✓ Vendor profile created")
    vendor = vendor_profile
except:
    # If VendorProfile doesn't exist, use None
    vendor = None
    print("Note: VendorProfile model not found, using None for vendor")

# Create products
products_data = [
    {'name': 'iPhone 15', 'category': 'Electronics', 'price': 999, 'stock': 50, 'featured': True},
    {'name': 'Samsung TV', 'category': 'Electronics', 'price': 599, 'stock': 30, 'featured': True},
    {'name': 'Sony Headphones', 'category': 'Electronics', 'price': 199, 'stock': 100},
    {'name': 'Cotton T-Shirt', 'category': 'Clothing', 'price': 25, 'stock': 200, 'best_seller': True},
    {'name': 'Jeans', 'category': 'Clothing', 'price': 60, 'stock': 150},
    {'name': 'Winter Jacket', 'category': 'Clothing', 'price': 130, 'stock': 80},
    {'name': 'Python Book', 'category': 'Books', 'price': 45, 'stock': 200, 'best_seller': True},
    {'name': 'Novel Collection', 'category': 'Books', 'price': 30, 'stock': 150},
    {'name': 'Floor Lamp', 'category': 'Home', 'price': 80, 'stock': 50},
    {'name': 'Coffee Table', 'category': 'Home', 'price': 200, 'stock': 25, 'featured': True},
    {'name': 'Yoga Mat', 'category': 'Sports', 'price': 35, 'stock': 100},
    {'name': 'Dumbbells', 'category': 'Sports', 'price': 150, 'stock': 40},
]

count = 0
for prod in products_data:
    category = category_objects[prod['category']]

    product, created = Product.objects.get_or_create(
        name=prod['name'],
        defaults={
            'slug': prod['name'].lower().replace(' ', '-'),
            'category': category,
            'vendor': vendor,
            'price': prod['price'],
            'stock': prod['stock'],
            'description': f'High quality {prod["name"]} - perfect for your needs.',
            'short_description': f'Amazing {prod["name"]} at great price!',
            'available': True,
            'featured': prod.get('featured', False),
            'best_seller': prod.get('best_seller', False),
        }
    )
    if created:
        count += 1
        print(f"✓ Added: {prod['name']} - ${prod['price']}")

print(f"\n" + "=" * 50)
print(f"✅ SUCCESS! Added {count} products")
print("=" * 50)
print(f"\n🌐 Start the server:")
print(f"   python manage.py runserver")
print(f"\n🔗 Visit: http://127.0.0.1:8000/")
print(f"\n🔐 Login credentials:")
print(f"   Admin: admin / admin123")
print(f"   Customer: customer / customer123")
print(f"   Vendor: vendor / vendor123")