from django.shortcuts import render , get_object_or_404 , redirect
from .models import Product
from django.core.paginator import Paginator
from django.db.models import Q

def home(request):
    products = Product.objects.all()[4:7]
    return render(request , "home.html" , {"products" : products})

def about(request):
    return render(request ,"about.html")

def contact(request):
    return render(request ,"contact.html")

from django.db.models import Q
from django.core.paginator import Paginator

def product_list(request):
    query = request.GET.get('q')

    products = Product.objects.all().order_by('id')

    if query:
        words = query.split()   # 🔥 THIS IS THE FIX
        q_objects = Q()

        for word in words:
            q_objects |= Q(name__icontains=word)
            q_objects |= Q(machine_function__icontains=word)

        products = products.filter(q_objects)

    paginator = Paginator(products, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query
    }
    return render(request, "products/products_list.html", context)


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    print(product)   # DEBUG LINE
    return render(request, 'products/product_detail.html', {'product': product})
