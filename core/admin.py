from django.contrib import admin
from .models import Role,User,Project,Task

admin.site.register(Role)
admin.site.register(User)
admin.site.register(Project)
admin.site.register(Task)