import random
import os
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from django.conf import settings
from faker import Faker
from PIL import Image, ImageDraw, ImageFont
import io
from ArenaCore.models import Category, Product, Order, OrderItem

class Command(BaseCommand):
    help = 'Populate database with fake data using Faker'

    def add_arguments(self, parser):
        parser.add_argument(
            '--categories',
            type=int,
            default=10,
            help='Number of categories to create (default: 10)'
        )
        parser.add_argument(
            '--products',
            type=int,
            default=50,
            help='Number of products to create (default: 50)'
        )
        parser.add_argument(
            '--orders',
            type=int,
            default=30,
            help='Number of orders to create (default: 30)'
        )
        parser.add_argument(
            '--with-images',
            action='store_true',
            help='Generate placeholder images for products'
        )

    def create_placeholder_image(self, product_name, category_name):
        """Create a simple placeholder image for a product"""
        # Create a 300x300 image with a random background color
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD', '#98D8C8', '#F7DC6F']
        bg_color = random.choice(colors)
        
        # Create image
        img = Image.new('RGB', (300, 300), color=bg_color)
        draw = ImageDraw.Draw(img)
        
        # Try to use a default font, fallback to default if not available
        try:
            font = ImageFont.truetype("arial.ttf", 24)
            small_font = ImageFont.truetype("arial.ttf", 16)
        except:
            font = ImageFont.load_default()
            small_font = ImageFont.load_default()
        
        # Add product name (truncated if too long)
        name = product_name[:20] + "..." if len(product_name) > 20 else product_name
        
        # Calculate text position to center it
        bbox = draw.textbbox((0, 0), name, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (300 - text_width) // 2
        y = (300 - text_height) // 2 - 20
        
        # Draw text with shadow effect
        draw.text((x+2, y+2), name, fill='black', font=font)
        draw.text((x, y), name, fill='white', font=font)
        
        # Add category
        cat_bbox = draw.textbbox((0, 0), category_name, font=small_font)
        cat_width = cat_bbox[2] - cat_bbox[0]
        cat_x = (300 - cat_width) // 2
        draw.text((cat_x+1, y+40+1), category_name, fill='black', font=small_font)
        draw.text((cat_x, y+40), category_name, fill='white', font=small_font)
        
        # Save to BytesIO
        img_io = io.BytesIO()
        img.save(img_io, format='PNG')
        img_io.seek(0)
        
        return ContentFile(img_io.getvalue(), name=f'{product_name.replace(" ", "_").lower()}.png')

    def handle(self, *args, **options):
        fake = Faker()
        
        # Clear existing data
        self.stdout.write('Clearing existing data...')
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        Product.objects.all().delete()
        Category.objects.all().delete()
        
        # Create Categories
        self.stdout.write(f'Creating {options["categories"]} categories...')
        categories = []
        category_names = [
            'Electronics', 'Gaming', 'Sports', 'Books', 'Clothing',
            'Home & Garden', 'Toys', 'Beauty', 'Automotive', 'Food',
            'Music', 'Movies', 'Health', 'Jewelry', 'Tools'
        ]
        
        for i in range(options['categories']):
            category = Category.objects.create(
                name=fake.random_element(elements=category_names) if i < len(category_names) else fake.word().title(),
                category_status=fake.random_element(elements=['Active', 'Inactive']),
                total=fake.random_int(min=0, max=1000)
            )
            categories.append(category)
        
        # Create Products
        self.stdout.write(f'Creating {options["products"]} products...')
        if options['with_images']:
            self.stdout.write('Generating placeholder images for products...')
            
        products = []
        for i in range(options['products']):
            category = fake.random_element(elements=categories)
            product_name = fake.catch_phrase()
            
            product = Product.objects.create(
                name=product_name,
                category=category,
                product_status=fake.random_element(elements=['In Stock', 'Out of Stock']),
                total=fake.random_int(min=0, max=500)
            )
            
            # Add image if requested
            if options['with_images']:
                try:
                    image_file = self.create_placeholder_image(product_name, category.name)
                    product.image.save(f'product_{product.id}.png', image_file, save=True)
                    if i % 10 == 0:  # Progress indicator
                        self.stdout.write(f'Generated {i+1} images...')
                except Exception as e:
                    self.stdout.write(f'Warning: Could not create image for {product_name}: {e}')
            
            products.append(product)
        
        # Create Orders
        self.stdout.write(f'Creating {options["orders"]} orders...')
        orders = []
        for _ in range(options['orders']):
            order = Order.objects.create(
                name=f"Order #{fake.random_int(min=1000, max=9999)}",
                total=fake.random_int(min=10, max=2000)
            )
            orders.append(order)
        
        # Create OrderItems
        self.stdout.write('Creating order items...')
        for order in orders:
            # Each order will have 1-5 items
            num_items = fake.random_int(min=1, max=5)
            for _ in range(num_items):
                quantity = fake.random_int(min=1, max=10)
                product = fake.random_element(elements=products)
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    total=quantity * fake.random_int(min=10, max=200)
                )
        
        # Update category and product totals based on created data
        self.stdout.write('Updating totals...')
        for category in categories:
            category.total = category.product_set.count()
            category.save()
        
        for product in products:
            product.total = sum(item.quantity for item in product.orderitem_set.all())
            product.save()
        
        # Update order totals
        for order in orders:
            order.total = sum(item.total for item in order.orderitem_set.all())
            order.save()
        
        success_msg = (
            f'Successfully created:\n'
            f'- {Category.objects.count()} categories\n'
            f'- {Product.objects.count()} products'
        )
        
        if options['with_images']:
            products_with_images = Product.objects.exclude(image='').count()
            success_msg += f' ({products_with_images} with images)'
            
        success_msg += (
            f'\n- {Order.objects.count()} orders\n'
            f'- {OrderItem.objects.count()} order items'
        )
        
        self.stdout.write(self.style.SUCCESS(success_msg))
