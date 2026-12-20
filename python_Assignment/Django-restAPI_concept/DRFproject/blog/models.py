from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class blog_model(models.Model):
    Title= models.CharField(max_length=40)
    body= models.TextField(max_length=300)
    creation_date = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.Title