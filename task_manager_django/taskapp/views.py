from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Task, Category
from .serializers import TaskSerializer, CategorySerializer

@login_required
def dashboard(request):
    tasks      = Task.objects.filter(user=request.user).order_by('-created_at')
    categories = Category.objects.filter(user=request.user)
    stats = {
        'total':       tasks.count(),
        'pending':     tasks.filter(status='pending').count(),
        'in_progress': tasks.filter(status='in_progress').count(),
        'done':        tasks.filter(status='done').count(),
        'high':        tasks.filter(priority='high').count(),
    }
    return render(request, 'taskapp/dashboard.html', {'tasks': tasks, 'categories': categories, 'stats': stats})

@login_required
def create_task(request):
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST['title'],
            description=request.POST.get('description',''),
            priority=request.POST.get('priority','medium'),
            status=request.POST.get('status','pending'),
            due_date=request.POST.get('due_date') or None,
            user=request.user
        )
        return redirect('dashboard')
    return render(request, 'taskapp/create_task.html')

@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.title       = request.POST['title']
        task.description = request.POST.get('description','')
        task.priority    = request.POST.get('priority','medium')
        task.status      = request.POST.get('status','pending')
        task.due_date    = request.POST.get('due_date') or None
        task.save()
        return redirect('dashboard')
    return render(request, 'taskapp/update_task.html', {'task': task})

@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.delete()
    return redirect('dashboard')

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class   = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self): return Task.objects.filter(user=self.request.user)
    def perform_create(self, serializer): serializer.save(user=self.request.user)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def api_task_stats(request):
    tasks = Task.objects.filter(user=request.user)
    return Response({
        'total': tasks.count(),
        'pending': tasks.filter(status='pending').count(),
        'in_progress': tasks.filter(status='in_progress').count(),
        'done': tasks.filter(status='done').count(),
        'high_priority': tasks.filter(priority='high').count(),
    })
