import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from apps.shop.models import Category, Product, ProductImage
from apps.accounts.models import User, VendorProfile
from django.core.files import File
from django.core.files.base import ContentFile
from decimal import Decimal
import random


def create_categories():
    categories_data = [
        {'name': 'Electronics', 'slug': 'electronics', 'description': 'Latest gadgets and electronic devices',
         'icon': 'fas fa-mobile-alt'},
        {'name': 'Clothing', 'slug': 'clothing', 'description': 'Fashionable clothing for men and women',
         'icon': 'fas fa-tshirt'},
        {'name': 'Shoes', 'slug': 'shoes', 'description': 'Comfortable and stylish footwear',
         'icon': 'fas fa-shoe-prints'},
        {'name': 'Books', 'slug': 'books', 'description': 'Best selling books and novels', 'icon': 'fas fa-book'},
        {'name': 'Home & Living', 'slug': 'home-living', 'description': 'Decor and furniture for your home',
         'icon': 'fas fa-home'},
        {'name': 'Sports', 'slug': 'sports', 'description': 'Sports equipment and accessories',
         'icon': 'fas fa-futbol'},
        {'name': 'Beauty', 'slug': 'beauty', 'description': 'Cosmetics and beauty products', 'icon': 'fas fa-heart'},
        {'name': 'Toys', 'slug': 'toys', 'description': 'Fun toys for all ages', 'icon': 'fas fa-gamepad'},
    ]

    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={
                'slug': cat_data['slug'],
                'description': cat_data['description'],
                'icon': cat_data['icon'],
                'is_active': True
            }
        )
        categories.append(category)
        print(f"✓ Created category: {category.name}")
    return categories


def create_vendor():
    # Create a test vendor user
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

    vendor_profile, created = VendorProfile.objects.get_or_create(
        user=vendor_user,
        defaults={
            'store_name': 'E-Shop Official Store',
            'store_slug': 'eshop-official',
            'description': 'Your trusted online shopping destination',
            'is_verified': True,
            'is_active': True
        }
    )
    print(f"✓ Vendor created: {vendor_profile.store_name}")
    return vendor_profile


def create_products(categories, vendor):
    products_data = [
        # Electronics
        {
            'name': 'Apple iPhone 15 Pro Max',
            'category': 'Electronics',
            'price': 1199.00,
            'compare_price': 1299.00,
            'stock': 50,
            'description': 'The latest iPhone with A17 Pro chip, 48MP camera, and titanium design. Features a 6.7-inch Super Retina XDR display with ProMotion.',
            'short_description': 'Latest iPhone with powerful features',
            'featured': True,
            'tags': 'apple,iphone,smartphone'
        },
        {
            'name': 'Samsung Galaxy S24 Ultra',
            'category': 'Electronics',
            'price': 1099.00,
            'compare_price': 1199.00,
            'stock': 45,
            'description': 'Samsung\'s flagship with 200MP camera, S Pen support, and Galaxy AI features. 6.8-inch Dynamic AMOLED 2X display.',
            'short_description': 'Premium Android smartphone',
            'featured': True,
            'tags': 'samsung,galaxy,android'
        },
        {
            'name': 'Sony WH-1000XM5 Headphones',
            'category': 'Electronics',
            'price': 349.00,
            'compare_price': 399.00,
            'stock': 100,
            'description': 'Industry-leading noise cancellation with exceptional sound quality. 30-hour battery life and comfortable design.',
            'short_description': 'Best noise-cancelling headphones',
            'featured': True,
            'tags': 'sony,headphones,audio'
        },
        {
            'name': 'Apple MacBook Pro 14"',
            'category': 'Electronics',
            'price': 1999.00,
            'stock': 30,
            'description': 'M3 Pro chip, 18GB memory, 512GB SSD. Perfect for professionals and creators.',
            'short_description': 'Powerful laptop for professionals',
            'featured': True,
            'tags': 'apple,macbook,laptop'
        },

        # Clothing
        {
            'name': 'Classic Cotton T-Shirt',
            'category': 'Clothing',
            'price': 24.99,
            'stock': 200,
            'description': '100% premium cotton t-shirt. Available in multiple colors. Comfortable fit for everyday wear.',
            'short_description': 'Comfortable cotton t-shirt',
            'best_seller': True,
            'tags': 'tshirt,cotton,clothing'
        },
        {
            'name': 'Slim Fit Jeans',
            'category': 'Clothing',
            'price': 59.99,
            'compare_price': 79.99,
            'stock': 150,
            'description': 'Premium denim jeans with stretch comfort. Classic slim fit design.',
            'short_description': 'Stylish slim fit jeans',
            'best_seller': True,
            'tags': 'jeans,denim,clothing'
        },
        {
            'name': 'Winter Jacket',
            'category': 'Clothing',
            'price': 129.99,
            'compare_price': 179.99,
            'stock': 80,
            'description': 'Warm winter jacket with water-resistant material. Perfect for cold weather.',
            'short_description': 'Warm winter jacket',
            'tags': 'jacket,winter,clothing'
        },

        # Shoes
        {
            'name': 'Running Shoes',
            'category': 'Shoes',
            'price': 89.99,
            'stock': 120,
            'description': 'Lightweight running shoes with cushioned sole for maximum comfort.',
            'short_description': 'Comfortable running shoes',
            'best_seller': True,
            'tags': 'shoes,running,sports'
        },
        {
            'name': 'Casual Sneakers',
            'category': 'Shoes',
            'price': 69.99,
            'compare_price': 89.99,
            'stock': 180,
            'description': 'Trendy sneakers for everyday wear. Breathable material and durable sole.',
            'short_description': 'Stylish casual sneakers',
            'tags': 'sneakers,casual,shoes'
        },
        {
            'name': 'Formal Leather Shoes',
            'category': 'Shoes',
            'price': 119.99,
            'stock': 60,
            'description': 'Premium leather formal shoes. Perfect for office and special occasions.',
            'short_description': 'Elegant formal shoes',
            'tags': 'formal,leather,shoes'
        },

        # Books
        {
            'name': 'The Great Gatsby',
            'category': 'Books',
            'price': 14.99,
            'stock': 300,
            'description': 'F. Scott Fitzgerald\'s masterpiece about the Jazz Age. A classic American novel.',
            'short_description': 'Classic American novel',
            'tags': 'book,classic,fiction'
        },
        {
            'name': 'Atomic Habits',
            'category': 'Books',
            'price': 19.99,
            'stock': 250,
            'description': 'James Clear\'s guide to building good habits and breaking bad ones.',
            'short_description': 'Best-selling self-help book',
            'best_seller': True,
            'tags': 'book,self-help,habits'
        },

        # Home & Living
        {
            'name': 'Floor Lamp',
            'category': 'Home & Living',
            'price': 79.99,
            'compare_price': 99.99,
            'stock': 50,
            'description': 'Modern floor lamp with adjustable height. LED compatible.',
            'short_description': 'Stylish modern lamp',
            'tags': 'lamp,home,lighting'
        },
        {
            'name': 'Throw Pillow Set',
            'category': 'Home & Living',
            'price': 29.99,
            'stock': 150,
            'description': 'Set of 2 decorative throw pillows. Soft and durable material.',
            'short_description': 'Decorative pillow set',
            'tags': 'pillow,home,decor'
        },

        # Sports
        {
            'name': 'Yoga Mat',
            'category': 'Sports',
            'price': 34.99,
            'stock': 100,
            'description': 'Non-slip yoga mat with carrying strap. Perfect for home workouts.',
            'short_description': 'Premium yoga mat',
            'tags': 'yoga,sports,fitness'
        },
        {
            'name': 'Dumbbell Set',
            'category': 'Sports',
            'price': 149.99,
            'stock': 40,
            'description': 'Adjustable dumbbell set for home gym. 5-50lbs adjustment.',
            'short_description': 'Adjustable dumbbells',
            'featured': True,
            'tags': 'fitness,gym,dumbbell'
        },

        # Beauty
        {
            'name': 'Facial Serum',
            'category': 'Beauty',
            'price': 49.99,
            'stock': 80,
            'description': 'Vitamin C serum for glowing skin. Reduces fine lines and wrinkles.',
            'short_description': 'Anti-aging serum',
            'tags': 'skincare,beauty,serum'
        },
        {
            'name': 'Perfume Gift Set',
            'category': 'Beauty',
            'price': 89.99,
            'stock': 60,
            'description': 'Luxury perfume set with 3 different scents. Perfect gift.',
            'short_description': 'Luxury perfume set',
            'tags': 'perfume,beauty,gift'
        },

        # Toys
        {
            'name': 'LEGO Building Set',
            'category': 'Toys',
            'price': 59.99,
            'stock': 120,
            'description': 'Creative building blocks for kids. 500+ pieces included.',
            'short_description': 'Creative building set',
            'best_seller': True,
            'tags': 'lego,toys,kids'
        },
        {
            'name': 'Remote Control Car',
            'category': 'Toys',
            'price': 39.99,
            'stock': 90,
            'description': 'High-speed RC car with rechargeable battery.',
            'short_description': 'Fun RC car',
            'tags': 'rc,toys,cars'
        }
    ]

    products = []
    for prod_data in products_data:
        category = next(c for c in categories if c.name == prod_data['category'])

        product, created = Product.objects.get_or_create(
            name=prod_data['name'],
            defaults={
                'slug': prod_data['name'].lower().replace(' ', '-'),
                'category': category,
                'vendor': vendor,
                'price': prod_data['price'],
                'compare_price': prod_data.get('compare_price'),
                'stock': prod_data['stock'],
                'description': prod_data['description'],
                'short_description': prod_data.get('short_description', ''),
                'available': True,
                'featured': prod_data.get('featured', False),
                'best_seller': prod_data.get('best_seller', False),
                'tags': prod_data.get('tags', ''),
            }
        )

        if created:
            print(f"✓ Created product: {product.name}")
        products.append(product)

    return products


def add_product_images(products):
    # Use placeholder images from placeholder images service
    image_urls = [
        'https://picsum.photos/id/0/500/500',  # Laptop
        'https://picsum.photos/id/1/500/500',  # Laptop
        'https://picsum.photos/id/20/500/500',  # Coffee
        'https://picsum.photos/id/21/500/500',  # Nature
        'https://picsum.photos/id/22/500/500',  # Bird
        'https://picsum.photos/id/23/500/500',  # Flowers
        'https://picsum.photos/id/24/500/500',  # Bridge
        'https://picsum.photos/id/25/500/500',  # City
        'https://picsum.photos/id/26/500/500',  # Waterfall
        'https://picsum.photos/id/27/500/500',  # Beach
    ]

    import urllib.request
    from django.core.files import File
    from tempfile import NamedTemporaryFile

    for i, product in enumerate(products):
        if i < len(image_urls):
            try:
                result = urllib.request.urlretrieve(image_urls[i % len(image_urls)])
                product.image.save(f'product_{product.id}.jpg', File(open(result[0], 'rb')))
                print(f"✓ Added image to: {product.name}")
            except Exception as e:
                print(f"✗ Could not add image to {product.name}: {e}")


def main():
    print("Creating test data for E-Commerce Platform...")
    print("-" * 40)

    # Create categories
    categories = create_categories()
    print()

    # Create vendor
    vendor = create_vendor()
    print()

    # Create products
    products = create_products(categories, vendor)
    print()

    # Add images
    # add_product_images(products)

    print("-" * 40)
    print(f"✓ Successfully created:")
    print(f"  - {len(categories)} categories")
    print(f"  - 1 vendor")
    print(f"  - {len(products)} products")
    print("\nYou can now login with:")
    print("  Admin: username=admin, password=admin123")
    print("  Vendor: username=vendor, password=vendor123")
    print("  Customer: register new account")


if __name__ == '__main__':
    main()