from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib.auth.models import User

from .models import *

def all_menu(request: HttpRequest):
    all_product = Products.objects.all()
    categorys = Category.objects.all()
    context = {
        'product': all_product,
        'cat': categorys,
        'active_cat': None,
    }
    return render(request, 'main/index.html', context)


def category_filter(request: HttpRequest, cat_id: int):
    category = Category.objects.get(pk=cat_id)
    products = Products.objects.filter(category=category)
    categorys = Category.objects.all()
    context = {
        'product': products,
        'cat': categorys,
        'active_cat': category,
    }
    return render(request, 'main/index.html', context)


def one_product(request: HttpRequest, pr_id: int):
    product = Products.objects.get(pk=pr_id)
    similar = Products.objects.filter(category=product.category).exclude(id=product.id)
    comments = Comment.objects.filter(product=product).order_by('-created_at')
    users = User.objects.all()
    context = {
        'pr': product,
        'similar': similar,
        'comments': comments,
        'users': users,
    }
    return render(request, 'main/detail.html', context)


def add_comment(request: HttpRequest, pr_id: int):
    product = Products.objects.get(pk=pr_id)
    user = User.objects.get(pk=request.POST.get('user'))
    text = request.POST.get('text')
    Comment.objects.create(product=product, user=user, text=text)
    return redirect('detail', pr_id)
