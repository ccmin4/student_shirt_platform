from django.shortcuts import render, redirect
from dashboard.models import Product

def browse(request):
    products = Product.objects.all()
    return render(request, 'browse/product_list.html', {'products': products})


def add_to_cart(request, product_id):
    cart = request.session.get('cart', [])
    cart.append(product_id)
    request.session['cart'] = cart
    return redirect('/orders/cart/')


def search(request):
    return render(request, 'browse/search.html')