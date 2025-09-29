from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from .models import Role,User,Project,Task
from .serializer import Roleserializer,Userserializer,Projectserializer,Taskserializer
from rest_framework import viewsets
from django.contrib.auth import authenticate

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAuthenticated,AllowAny

class RoleViewSets(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = Roleserializer
    queryset = Role.objects.all()
class ProjectViewSets(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = Projectserializer
    queryset = Project.objects.all()    

class TaskViewSets(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = Taskserializer
    queryset = Task.objects.all()

class UserViewSets(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = Userserializer
    queryset = User.objects.all()    