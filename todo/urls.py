from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.signup, name='signup'),
    path('login/', views.loginn, name='login'),
    path('addtodo/', views.addtodo, name='addtodo'),
    path ('todolist/', views.todolist, name='todolist'),
    path('edittodo/<int:id>/', views.editTodo, name='edittodo'),
    path('delete/<int:id>/', views.deleteTodo, name='deleteTodo'),
    path('complete/<int:id>/', views.markComplete, name='markComplete'),
    path('logout/', views.logoutt, name='logout'),
]
