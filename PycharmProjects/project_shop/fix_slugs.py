# fix_slugs.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from apps.shop.models import Category
from django.utils.text import slugify

# Fix all category slugs
categories = Category.objects.all()
for category in categories:
    old_slug = category.slug
    new_slug = slugify(category.name)
    category.slug = new_slug
    category.save()
    print(f"Fixed: {category.name} -> {new_slug}")

print("\n✅ All category slugs fixed!")