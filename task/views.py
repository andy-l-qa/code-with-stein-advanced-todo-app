from django.shortcuts import render

from .models import Task

def frontpage(request):
    title = 'This is a front page'
    # tasks = Task.objects.all()
    tasks = Task.objects.filter(is_done=False)

    context = {
        'title': title,
        'tasks': tasks
    }
    return render(request, 'task/frontpage.html', context)
