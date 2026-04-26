from django.shortcuts import render, redirect
from products.models import Product

def cart_view(request):
    cart = request.session.get('cart', {})

    products = []
    total_price = 0

    for id, qty in cart.items():
        try:
            product = Product.objects.get(id=int(id))
            product.qty = qty
            product.total = product.price * qty

            total_price += product.total
            products.append(product)
        except:
            pass

    return render(request, 'cart.html', {
        'products': products,
        'total_price': total_price
    })
    
    

def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    id = str(id)

    if id in cart:
        cart[id] += 1
    else:
        cart[id] = 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('/cart/')

from django.shortcuts import redirect

def remove_from_cart(request, id):
    cart = request.session.get('cart', {})

    id = str(id)

    if id in cart:
        del cart[id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('/cart/')

def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('/cart/')

    # cart clear
    request.session['cart'] = {}
    request.session.modified = True

    return redirect('/cart/success/')

def success(request):
    return render(request, 'success.html')