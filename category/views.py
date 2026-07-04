from django.shortcuts import render

from .models import Category

def detail(request, pk):
    category = Category.objects.get(pk=pk)

    context = {
        'category': category,
    }

    return render(request, 'category/detail.html', context)
