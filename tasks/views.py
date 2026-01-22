from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify

from .forms import DeleteTaskForm, EditTaskForm
from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task/list.html', {'tasks': tasks})


def task_list_pending(request):
    tasks = Task.objects.filter(completed=False)
    return render(request, 'tasks/task/pending.html', {'tasks': tasks})


def task_list_completed(request):
    tasks = Task.objects.filter(completed=True)
    return render(request, 'tasks/task/completed.html', {'tasks': tasks})


def add_task(request):
    if request.method == 'POST':
        task_name = request.POST.get('name')
        task_description = request.POST.get('description')
        if task_name and task_description:
            task_slug = slugify(task_name)
            Task.objects.create(name=task_name, description=task_description, slug=task_slug)
            return redirect('tasks:task-list')
        else:
            return HttpResponse('Titulo y contenido requeridos!')
    return render(request, 'tasks/task/add.html')


def task_detail(request, task_slug: str):
    task = get_object_or_404(Task, slug=task_slug)
    return render(request, 'tasks/task/detail.html', {'task': task})


def delete_task(request, task_slug: str):
    qs = Task.objects.filter(slug=task_slug)
    task = qs.first()
    if task is None:
        raise Http404('Tarea no encontrada')

    if request.method == 'POST':
        task.delete()
        return redirect('tasks:task-list')

    form = DeleteTaskForm(instance=task)
    return render(request, 'tasks/task/delete.html', {'form': form, 'task': task})


def edit_task(request, task_slug: str):
    task = get_object_or_404(Task, slug=task_slug)
    if request.method == 'POST':
        form = EditTaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.slug = slugify(task.name)
            task.save()
            return redirect('tasks:task-list')
    else:
        form = EditTaskForm(instance=task)
    return render(request, 'tasks/task/edit.html', {'form': form, 'task': task})


def toggle_task(request, task_slug: str):
    task = get_object_or_404(Task, slug=task_slug)
    task.completed = not task.completed
    task.save()
    return redirect('tasks:task-list')
