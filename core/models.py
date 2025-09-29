from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError

class Role(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class User(AbstractUser):
    rol = models.ForeignKey(Role,null=True,blank=True, on_delete=models.CASCADE, related_name='users')
    
    def __str__(self):
        return self.username

class Project(models.Model):
    project_name = models.CharField(max_length=100)
    description = models.TextField()
    created_by = models.ForeignKey(User,null=True,blank=True, on_delete=models.CASCADE, related_name='projects')

    def clean(self):
        if self.created_by and self.created_by.rol and self.created_by.rol.name != "Coordinator":
            raise ValidationError("Only users with role 'Coordinator' can be assigned as project")
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)    
        
    def __str__(self):
        return self.project_name      

class Task(models.Model):
    STATUS_CHOICES = [
        ("PENDING","pending"),
        ("IN_PROGRESS","in_progress"),
        ("DONE",'done'),
    ]


    title = models.CharField(max_length=100)
    description = models.TextField()
    project = models.ForeignKey(Project,null=True,blank=True, on_delete=models.CASCADE, related_name='tasks')  
    status = models.CharField(choices=STATUS_CHOICES,default="PENDING") 
    assigned_to  =models.ForeignKey(User,null=True,blank=True, on_delete=models.CASCADE, related_name='tasks') 

    def clean(self):
        if self.assigned_to and self.assigned_to.rol and self.assigned_to.rol.name != 'Employee':
            raise ValidationError("Only users with role 'Employee' can be assigned to tasks")
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)    
    def __str__(self):
        return self.title
        