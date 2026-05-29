from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from materials.views import CourseViewSet
from users.views import UserViewSet, PaymentViewSet

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'users', UserViewSet, basename='user')
router.register(r'payments', PaymentViewSet, basename='payment')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/', include('materials.urls')),
]