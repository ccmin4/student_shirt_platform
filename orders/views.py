from django.shortcuts import render
from dashboard.models import Product

def cart(request):
    cart = request.session.get('cart', [])
    products = Product.objects.filter(id__in=cart)
    total = sum(p.price for p in products)

    return render(request, 'orders/cart.html', {
        'products': products,
        'total': total
    })

def checkout(request):
    if request.method == 'POST':
        # clear cart after order
        request.session['cart'] = []
        return render(request, 'orders/success.html')

    return render(request, 'orders/checkout.html')