from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet, basename='task')
urlpatterns = [
    path('',                       views.dashboard,    name='dashboard'),
    path('task/create/',           views.create_task,  name='create_task'),
    path('task/<int:pk>/update/',  views.update_task,  name='update_task'),
    path('task/<int:pk>/delete/',  views.delete_task,  name='delete_task'),
    path('api/',                   include(router.urls)),
    path('api/stats/',             views.api_task_stats, name='api_stats'),
    path('api-auth/',              include('rest_framework.urls')),
]
