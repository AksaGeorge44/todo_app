from django.urls import path
from . import views

app_name = 'todos'

urlpatterns = [
    path('', views.index, name='index'),              # list & create form
    path('todo/<int:pk>/', views.detail, name='detail'),  # view single
    path('todo/<int:pk>/edit/', views.edit, name='edit'),
    path('todo/<int:pk>/delete/', views.delete, name='delete'),
    path('todo/<int:pk>/toggle/', views.toggle, name='toggle'),  # JS toggle
]
