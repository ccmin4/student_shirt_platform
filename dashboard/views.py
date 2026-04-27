from django.shortcuts import render, redirect
from .models import Product

def dashboard_home(request):
    products = Product.objects.filter(user=request.user)
    return render(request, 'dashboard/dashboard.html', {'products': products})

def upload_product(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description'),
            price=request.POST.get('price'),
            designer=request.POST.get('designer'),
            rating=request.POST.get('rating'),
            image=request.FILES.get('image'),
            user=request.user
        )
        return redirect('/dashboard/')

    return render(request, 'dashboard/upload_product.html')