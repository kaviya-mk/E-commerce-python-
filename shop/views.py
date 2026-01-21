from django.shortcuts import render,get_object_or_404,HttpResponse,redirect
from .models import Category,Product,Favourite,Cart
import json
from django.http import JsonResponse
# category controls
def index(request ):
    category = Category.objects.all()
    return render(request,"list.html",{"category":category})

#product controls
def products(request):
    products = Product.objects.all()
    return render(request,"product/list.html",{"products":products})

def product_list(request,id):
    products = Product.objects.filter(category_id = id,)
    return render(request,"product/list.html",{"products":products})

def product_details(request,id):
    product = get_object_or_404(Product,id = id)
    if product is not None:
        return render(request,"product/product-details.html",{"product":product})

def add_fav(request):
    if request.headers.get("x-requested-with") == 'XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.loads(request.body)
            product_id = data["product_id"]
            Favourite.objects.create(user = request.user,product_id = product_id)
            return JsonResponse({"status":"favourite added successfully"})

def get_fav(request):
    favourites = Favourite.objects.all()
    return render(request,"product/fav-list.html",{"favourites":favourites})

def del_fav(request,id):
    favourite = Favourite.objects.get(id= id )
    favourite.delete()
    return redirect("/shop/fav/")


def add_cart(request):
    if request.headers.get("x-requested-with") == 'XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.loads(request.body)
            product_id = data["product_id"]
            product_qty = data["product_qty"]
            Cart.objects.create(user = request.user,product_id=product_id,product_qty=product_qty)
            return JsonResponse({"status":"Product added in Cart"})
    return HttpResponse("Hi")

def get_cart(request):
    carts = Cart.objects.all()
    return render(request,"product/cart-list.html",{"carts":carts})

def del_cart(request,id):
    cart = Cart.objects.get(id= id )
    cart.delete()
    return redirect("/shop/carts/")

def home(request):
    products = Product.objects.all()
    return render(request,"product/list.html",{"products":products})