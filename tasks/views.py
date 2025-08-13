from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import Task
from .serializers import TaskSerializer

# CRUD
class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

# Toggle status
class ToggleTaskStatusView(APIView):
    def put(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.status = not task.status
        task.save()
        return Response(TaskSerializer(task).data)
