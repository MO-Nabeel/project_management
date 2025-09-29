from rest_framework import serializers
from django.contrib.auth.models import AbstractUser
from .models import User,Role,Project,Task


class Roleserializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id','name','description']

class Userserializer(serializers.ModelSerializer):
    rol = serializers.StringRelatedField(read_only=True)   # show role name in GET
    rol_id = serializers.PrimaryKeyRelatedField(           # use rol_id in POST
        queryset=Role.objects.all(), source='rol', write_only=True
    )
    username = serializers.CharField(required=True)        # force required
    email = serializers.EmailField(required=True)          # force required
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'rol', 'rol_id', 'password']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = AbstractUser(**validated_data)
        user.set_password(password)
        user.save()
        return user

class Projectserializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id','project_name','description','created_by']

class Taskserializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id','title','description','project','status','assigned_to']        