from django.shortcuts import render

from ArenaCore.models import Category, Product, Order


# Create your views here.

def home(request):
    # Get counts for dashboard stats
    categories_count = Category.objects.count()
    products_count = Product.objects.count()
    orders_count = Order.objects.count()
    
    # Get recent items for dashboard
    recent_categories = Category.objects.all().order_by('-created_at')[:5]
    recent_products = Product.objects.select_related('category').order_by('-created_at')[:5]
    
    context = {
        'categories_count': categories_count,
        'products_count': products_count,
        'orders_count': orders_count,
        'recent_categories': recent_categories,
        'recent_products': recent_products,
    }
    
    return render(request, 'template/home.html', context)

def categories_table(request):
    categories = Category.objects.all().order_by('-created_at')
    return render(request, 'template/tables/categories.html', {'categories': categories})

def products_table(request):
    products = Product.objects.select_related('category').all().order_by('-created_at')
    return render(request, 'template/tables/products.html', {'products': products})

def orders_table(request):
    orders = Order.objects.prefetch_related('orderitem_set__product').all().order_by('-created_at')
    return render(request, 'template/tables/orders.html', {'orders': orders})