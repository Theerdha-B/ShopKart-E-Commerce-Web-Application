
from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, Product 
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse


def signup(request):
    if request.method == 'POST':
        uname = request.POST['username']
        pwd = request.POST['password']
        cpwd = request.POST['confirm_password']

        if pwd != cpwd:
            return HttpResponse("Passwords do not match")

        if User.objects.filter(username=uname).exists():
            return HttpResponse("Username already exists")

        User.objects.create_user(username=uname, password=pwd)
        return redirect('login')

    return render(request, 'signup.html')


def login_user(request):
    if request.method == 'POST':
        uname = request.POST['username']
        pwd = request.POST['password']
        next_url = request.POST.get('next')

        user = authenticate(request, username=uname, password=pwd)
        if user:
            login(request, user)
            return redirect(next_url or 'home')

        return HttpResponse("Invalid username or password")

    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def home(request):
    products = Product.objects.prefetch_related('images')
    return render(request, 'home.html',{'products':products})
    
# ---------- PRODUCTS ----------

@login_required(login_url='login')
def product_list(request):
    products = Product.objects.all()
    return render(request, 'prod_list.html', {'products': products})


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})


# ---------- CART ----------

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    cart[product_id] = cart.get(product_id, 0) + 1
    request.session['cart'] = cart

    return redirect('cart')


def cart(request):
    cart_data = request.session.get('cart', {})
    items = []
    total = 0

    for pid, qty in cart_data.items():
        product = get_object_or_404(Product, id=pid)
        subtotal = product.price * qty
        total += subtotal

        items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {'items': items, 'total': total})


# ---------- BUY NOW ----------

def buy_now(request, product_id):
    request.session['buy_now'] = {
        'product_id': product_id,
        'quantity': 1
    }
    request.session.pop('cart', None)

    return redirect('checkout')
    

def checkout(request):
    items = []
    total = 0

    if 'buy_now' in request.session:
        data = request.session['buy_now']
        product = get_object_or_404(Product, id=data['product_id'])
        qty = data['quantity']
        subtotal = product.price * qty
        total = subtotal

        items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    elif 'cart' in request.session:
        for pid, qty in request.session['cart'].items():
            product = get_object_or_404(Product, id=pid)
            subtotal = product.price * qty
            total += subtotal

            items.append({
                'product': product,
                'quantity': qty,
                'subtotal': subtotal
            })

    return render(request, 'checkout.html', {'items': items, 'total': total})
    

def fruits(request):
    products = Product.objects.filter(category__icontains='fruit')
    return render(request, 'prod_list.html', {'products': products})

def vegitables(request):
    products = Product.objects.filter(category__icontains='veg')
    return render(request, 'prod_list.html', {'products': products})

def dairy(request):
    products = Product.objects.filter(category__icontains='dairy')
    return render(request, 'prod_list.html', {'products': products})

def search(request):
    query = request.GET.get('search')

    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()

    return render(request, 'search.html', {'products': products})
    
def place_order(request):
    if request.method == "POST":
        return redirect("payment")

    return redirect("cart")


def payment(request):
    if request.method == "POST":
        card = request.POST.get("card_number")
        upi = request.POST.get("upi")

        messages.success(request, "✅ Payment successful! Your order has been placed.")
        return  render(request, "myorder.html")
    
    return render(request, "payment.html")

