from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self): return self.name

class Task(models.Model):
    PRIORITY = [('low','Low'),('medium','Medium'),('high','High')]
    STATUS   = [('pending','Pending'),('in_progress','In Progress'),('done','Done')]
    title       = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    priority    = models.CharField(max_length=10, choices=PRIORITY, default='medium')
    status      = models.CharField(max_length=15, choices=STATUS, default='pending')
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    user        = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at  = models.DateTimeField(auto_now_add=True)
    due_date    = models.DateField(null=True, blank=True)
    def __str__(self): return self.title
