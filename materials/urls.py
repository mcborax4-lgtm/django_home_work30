from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, LessonListView, LessonDetailView, LessonCreateView, LessonUpdateView, LessonDestroyView
from .views import SubscriptionView

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = [
    path('lessons/', LessonListView.as_view(), name='lesson-list'),
    path('lessons/<int:pk>/', LessonDetailView.as_view(), name='lesson-detail'),
    path('lessons/create/', LessonCreateView.as_view(), name='lesson-create'),
    path('lessons/<int:pk>/update/', LessonUpdateView.as_view(), name='lesson-update'),
    path('lessons/<int:pk>/delete/', LessonDestroyView.as_view(), name='lesson-delete'),
path('courses/<int:pk>/subscribe/', SubscriptionView.as_view(), name='course-subscribe'),
] + router.urls