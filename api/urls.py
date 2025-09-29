from django.urls import path,include
from core.views import RoleViewSets,ProjectViewSets,TaskViewSets,UserViewSets
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
router = DefaultRouter()
router.register(r'user', UserViewSets, basename='user'),
router.register(r'role', RoleViewSets, basename='role'),
router.register(r'project', ProjectViewSets, basename='project'),
router.register(r'task', TaskViewSets, basename='task'),

urlpatterns = [
    path('',include(router.urls)),
    path('token/',TokenObtainPairView.as_view(),name="token_obtain_pair"),
    path('token/refresh',TokenRefreshView.as_view(),name="token_refresh")
]

