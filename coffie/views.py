from django.shortcuts import render

def home(request):
    context = {}
    return render(request, 'index.html', context)

def products(request):
    context = {}
    return render(request, 'product-single.html', context)

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def contact(request):
    return render(request, 'contact.html')

def blog(request):
    context = {}
    return render(request, 'blog.html', context)

def blog_single(request, post_id):
    context = {}
    return render(request, 'blog-single.html', context)

def shop(request):
    context = {}
    return render(request, 'shop.html', context)

def product_single(request, product_id):
    context = {}
    return render(request, 'product-single.html', context)

def cart(request):
    context = {}
    return render(request, 'cart.html', context)

def checkout(request):
    context = {}
    return render(request, 'checkout.html', context)