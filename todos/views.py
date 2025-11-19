from django.shortcuts import render, get_object_or_404, redirect
from .models import Todo
from django.urls import reverse
from django.views.decorators.http import require_POST

def index(request):
    # show all todos and handle create
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Todo.objects.create(title=title, description=description)
        return redirect('todos:index')

    todos = Todo.objects.order_by('-created_at')
    return render(request, 'todos/index.html', {'todos': todos})

def detail(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    return render(request, 'todos/detail.html', {'todo': todo})

def edit(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        todo.title = title if title else todo.title
        todo.description = description
        todo.save()
        return redirect('todos:detail', pk=todo.pk)
    return render(request, 'todos/edit.html', {'todo': todo})

@require_POST
def delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.delete()
    return redirect('todos:index')

@require_POST
def toggle(request, pk):
    # toggles completed state (called by JS fetch)
    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save()
    return redirect('todos:index')
