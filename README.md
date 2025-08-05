# GameArena - Django Management System

A comprehensive Django-based management system for game products, categories, and orders with modern Bootstrap UI and image support.

## Features

- **Dashboard**: Modern Bootstrap-based dashboard with real-time statistics
- **Category Management**: Create and manage product categories with status tracking
- **Product Management**: Full product management with image upload support
- **Order System**: Complete order management with order items tracking
- **Image Support**: Product images with automatic placeholder generation
- **Responsive Design**: Mobile-friendly Bootstrap 5 interface
- **Data Population**: Faker-based data generation with sample images

## Screenshots

### Dashboard
- Real-time statistics for categories, products, and orders
- Recent activity tracking
- Quick action navigation

### Product Management
- Product table with image thumbnails
- Category relationships
- Stock status indicators
- Responsive data tables

## Technology Stack

- **Backend**: Django 5.2.4
- **Frontend**: Bootstrap 5.3.0 with Bootstrap Icons
- **Database**: SQLite (default)
- **Image Processing**: Pillow 10.4.0
- **Data Generation**: Faker 25.9.2

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd GameArena
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate with sample data**
   ```bash
   # Basic data
   python manage.py populate_data
   
   # With generated images
   python manage.py populate_data --with-images
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## Usage

### Accessing the Application

- **Dashboard**: http://127.0.0.1:8000/
- **Categories**: http://127.0.0.1:8000/categories/
- **Products**: http://127.0.0.1:8000/products/
- **Orders**: http://127.0.0.1:8000/orders/
- **Admin Panel**: http://127.0.0.1:8000/admin/

### Management Commands

#### Populate Data
```bash
# Create sample data
python manage.py populate_data

# With custom quantities
python manage.py populate_data --categories 15 --products 100 --orders 50

# Generate placeholder images
python manage.py populate_data --with-images
```

## Project Structure

```
GameArena/
├── ArenaCore/                 # Main Django app
│   ├── management/
│   │   └── commands/
│   │       └── populate_data.py  # Data population command
│   ├── migrations/            # Database migrations
│   ├── models.py             # Data models
│   ├── views.py              # View functions
│   ├── urls.py               # URL patterns
│   └── admin.py              # Admin configuration
├── GameArena/                # Django project settings
│   ├── settings.py           # Project settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── templates/                # HTML templates
│   └── template/
│       ├── base.html         # Base template
│       ├── home.html         # Dashboard template
│       └── tables/           # Data table templates
├── media/                    # Uploaded files (gitignored)
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Models

### Category
- Name, status (Active/Inactive)
- Product count tracking
- Created/updated timestamps

### Product
- Name, category relationship
- Stock status (In Stock/Out of Stock)
- Image upload support
- Sales tracking
- Created/updated timestamps

### Order
- Order name and total amount
- Created/updated timestamps

### OrderItem
- Order-Product relationship
- Quantity and item total
- Created/updated timestamps

## Features in Detail

### Image Management
- Automatic placeholder image generation
- Product image thumbnails in tables
- Media file handling with proper URLs
- Fallback icons for products without images

### Dashboard Analytics
- Real-time count statistics
- Recent activity displays
- Quick navigation cards
- Responsive design

### Data Population
- Realistic fake data generation
- Customizable quantities
- Automatic relationship creation
- Progress indicators

## Development

### Adding New Features
1. Create models in `ArenaCore/models.py`
2. Run `python manage.py makemigrations`
3. Apply with `python manage.py migrate`
4. Create views in `ArenaCore/views.py`
5. Add URL patterns in `ArenaCore/urls.py`
6. Create templates in `templates/template/`

### Customization
- Modify Bootstrap theme in `base.html`
- Update color schemes in CSS
- Add new model fields and relationships
- Extend management commands

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For support, please open an issue on GitHub or contact the development team.

---

**GameArena** - Built with Django and Bootstrap for modern web management.
