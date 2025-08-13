from django.urls import path
from .views import TaskListCreateView, TaskRetrieveUpdateDeleteView, ToggleTaskStatusView

urlpatterns = [
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRetrieveUpdateDeleteView.as_view(), name='task-rud'),
    path('tasks/<int:pk>/toggle/', ToggleTaskStatusView.as_view(), name='task-toggle'),
]
