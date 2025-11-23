from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Todo(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    content=models.TextField()
    added_data=models.DateField(auto_now_add=True) # auto now add means that while automatically adding the current date we use.
    due_date=models.DateField()
    options=(

        ('pending','pending'),
        ('completed','completed')
    )
    status=models.CharField(max_length=100,default="pending",choices=options)