import requests
import os
from pathlib import Path

# Create images directory
img_dir = Path('sample_images')
img_dir.mkdir(exist_ok=True)

# Free stock photos for products
images_to_download = {
    'iphone_15.jpg': 'https://images.unsplash.com/photo-1591337676887-a217a6970a8a?w=400',
    'samsung_tv.jpg': 'https://images.unsplash.com/photo-1593784991095-a205069470b6?w=400',
    'sony_headphones.jpg': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400',
    'tshirt.jpg': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400',
    'jeans.jpg': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=400',
    'jacket.jpg': 'https://images.unsplash.com/photo-1539533113208-f6df8cc8b543?w=400',
    'book.jpg': 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400',
    'lamp.jpg': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400',
    'yoga_mat.jpg': 'https://images.unsplash.com/photo-1592432678016-5e8c1a2a5a2f?w=400',
    'dumbbells.jpg': 'https://images.unsplash.com/photo-1581009146145-b5ef050c2e1e?w=400',
}

print("Downloading sample images...")
for filename, url in images_to_download.items():
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            filepath = img_dir / filename
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"✅ Downloaded: {filename}")
    except Exception as e:
        print(f"❌ Error downloading {filename}: {e}")

print(f"\n✅ Images saved to: {img_dir.absolute()}")
print("You can now upload these images via admin panel")