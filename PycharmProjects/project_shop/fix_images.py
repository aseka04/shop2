import os
import django
from django.core.files import File
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from apps.shop.models import Product


def create_placeholder_image(product_name, size=(400, 400)):
    """Create a placeholder image with product name"""
    img = Image.new('RGB', size, color=(102, 126, 234))
    draw = ImageDraw.Draw(img)

    # Draw a simple icon
    draw.rectangle([(size[0] // 2 - 50, size[1] // 2 - 50),
                    (size[0] // 2 + 50, size[1] // 2 + 50)],
                   fill=(255, 255, 255), outline=None)

    # Save to bytes
    buffer = BytesIO()
    img.save(buffer, format='JPEG', quality=85)
    buffer.seek(0)
    return buffer


def add_placeholder_images():
    products = Product.objects.filter(image__isnull=True)

    for product in products:
        try:
            # Create placeholder image
            img_buffer = create_placeholder_image(product.name)
            filename = f"placeholder_{product.id}.jpg"
            product.image.save(filename, File(img_buffer), save=True)
            print(f"✅ Added placeholder image to: {product.name}")
        except Exception as e:
            print(f"❌ Error for {product.name}: {e}")


if __name__ == '__main__':
    print("Adding placeholder images to products without images...")
    add_placeholder_images()
    print("\n✅ Done!")