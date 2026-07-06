from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Category

@login_required
def detail(request, pk):
    category = Category.objects.get(pk=pk)

    context = {
        'category': category,
    }

    return render(request, 'category/detail.html', context)
