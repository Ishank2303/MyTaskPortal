from django.contrib import admin
from django.shortcuts import redirect, render ,get_object_or_404
from django.contrib.auth.models import User
from .models import Todo
from django.contrib.auth import authenticate, login , logout


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        print(username, email, password)  # Debugging statement
        # Create a new user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('login')
    return render(request, 'signup.html')

def loginn(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        loginuser = authenticate(request, username=username, password=password)
        if loginuser is not None:
            login(request, loginuser)
            return redirect('addtodo')
        else:
            return redirect('login')
    return render(request, 'login.html')

def addtodo(request):

    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':

        title = request.POST.get('title')
        description = request.POST.get('description')

        Todo.objects.create(
            user=request.user,
            title=title,
            description=description
        )

        return redirect('todolist')

    total_tasks = Todo.objects.filter(user=request.user).count()

    completed_tasks = Todo.objects.filter(
        user=request.user,
        completed=True
    ).count()

    pending_tasks = Todo.objects.filter(
        user=request.user,
        completed=False
    ).count()

    context = {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks
    }

    return render(request, 'todo.html', context)


def todolist(request):
    if not request.user.is_authenticated:
        return redirect('login')

    todos = Todo.objects.filter(user=request.user)
    return render(request, 'todolist.html', {'todos': todos})


def editTodo(request, id):

    todo = get_object_or_404(Todo, id=id)

    if request.method == "POST":

        todo.title = request.POST.get('title')
        todo.description = request.POST.get('description')

        todo.save()

        return redirect('todolist')

    return render(request, 'todo.html', {
        'todo': todo
    })

def deleteTodo(request, id):

    todo = get_object_or_404(Todo, id=id)

    if request.method == "POST":
        todo.delete()
        return redirect('todolist')

    return redirect('todolist')


def markComplete(request, id):

    todo = get_object_or_404(Todo, id=id)

    todo.completed = True

    todo.save()

    return redirect('todolist')

def logoutt(request):

    logout(request)

    return redirect('login')