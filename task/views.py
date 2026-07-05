from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .models import Task
from category.models import Category

from .froms import TaskForm

def frontpage(request):
    title = 'This is a front page'
    # tasks = Task.objects.all()
    tasks = Task.objects.filter(is_done=False)
    categories = Category.objects.all()

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('/')
    else:
        form = TaskForm()

    context = {
        'title': title,
        'tasks': tasks,
        'categories': categories,
        'form': form,
    }

    return render(request, 'task/frontpage.html', context)

def search(request):
    query = request.GET.get('query', '')

    if query:
        tasks = Task.objects.filter(Q(title__icontains=query) | Q(description__icontains=query))
    else:
        tasks = []

    context = {
        'query': query,
        'tasks': tasks,
    }

    return render(request, 'task/search.html', context)

def edit_task(request, pk):
    # task = Task.objects.get(pk=pk)
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()

            return redirect('frontpage')
    else:
        form = TaskForm(instance=task)

    context = {
        'form': form,
    }

    return render(request, 'task/edit.html', context)

def mark_completed(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_done = True
    task.save()

    return redirect('frontpage')

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()

    return redirect('frontpage')