from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail

from .models import Task
from category.models import Category

from .froms import TaskForm

@login_required
def frontpage(request):
    title = 'This is a front page'
    # tasks = Task.objects.all()
    tasks = Task.objects.filter(user=request.user).filter(is_done=False)
    categories = Category.objects.all()

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            # form.save()
            task = form.save(commit=False) # Because we are not storing it in the DB yet.
            task.user = request.user
            task.save()

            send_mail(
                "The subject",
                "the message",
                "from@mail.com",
                ["to1@mail.com", "to2@mail.com",],
                fail_silently=False
            )

            messages.success(request, 'The task was added', extra_tags='bg-emerald-500')

            return redirect('/')
    else:
        form = TaskForm()

    page = request.GET.get('page', 1)
    paginator = Paginator(tasks, 2)
    try:
        tasks = paginator.page(page)
    except PageNotAnInteger:
        tasks = paginator.page(1)
    except EmptyPage:
        tasks = paginator.page(tasks.num_pages)

    context = {
        'title': title,
        'tasks': tasks,
        'categories': categories,
        'form': form,
    }

    return render(request, 'task/frontpage.html', context)

@login_required
def search(request):
    query = request.GET.get('query', '')

    if query:
        tasks = Task.objects.filter(user=request.user).filter(Q(title__icontains=query) | Q(description__icontains=query))
    else:
        tasks = []

    context = {
        'query': query,
        'tasks': tasks,
    }

    return render(request, 'task/search.html', context)

@login_required
def edit_task(request, pk):
    # task = Task.objects.get(pk=pk)
    task = get_object_or_404(Task, pk=pk, user=request.user)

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

@login_required
def mark_completed(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.is_done = True
    task.save()

    return redirect('frontpage')

@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.delete()

    return redirect('frontpage')