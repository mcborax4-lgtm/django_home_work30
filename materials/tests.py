from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import User
from .models import Course, Lesson, Subscription


class LessonCRUDTestCase(APITestCase):

    def setUp(self):
        # создаём пользователя и авторизуемся
        self.user = User.objects.create_user(email='test@test.com', password='test123')
        self.client.force_authenticate(user=self.user)

        # создаём курс и урок для тестов
        self.course = Course.objects.create(title='Тестовый курс', owner=self.user)
        self.lesson = Lesson.objects.create(
            title='Тестовый урок',
            course=self.course,
            owner=self.user,
            video_url='https://youtube.com/watch?v=test'
        )

    def test_lesson_list(self):
        response = self.client.get(reverse('lesson-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_lesson_create(self):
        data = {
            'title': 'Новый урок',
            'course': self.course.id,
            'video_url': 'https://youtube.com/watch?v=new'
        }
        response = self.client.post(reverse('lesson-create'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_lesson_create_invalid_url(self):
        """Проверяем что нельзя добавить ссылку не на youtube"""
        data = {
            'title': 'Плохой урок',
            'course': self.course.id,
            'video_url': 'https://vk.com/video123'
        }
        response = self.client.post(reverse('lesson-create'), data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_lesson_detail(self):
        response = self.client.get(reverse('lesson-detail', args=[self.lesson.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_lesson_update(self):
        data = {
            'title': 'Обновлённый урок',
            'course': self.course.id,
            'video_url': 'https://youtube.com/watch?v=updated'
        }
        response = self.client.put(reverse('lesson-update', args=[self.lesson.id]), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_lesson_delete(self):
        response = self.client.delete(reverse('lesson-delete', args=[self.lesson.id]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class SubscriptionTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(email='sub@test.com', password='test123')
        self.client.force_authenticate(user=self.user)
        self.course = Course.objects.create(title='Курс для подписки', owner=self.user)

    def test_subscribe(self):
        """Подписываемся на курс"""
        url = reverse('course-subscribe', args=[self.course.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Subscription.objects.filter(user=self.user, course=self.course).exists())

    def test_unsubscribe(self):
        """Отписываемся от курса"""
        Subscription.objects.create(user=self.user, course=self.course)
        url = reverse('course-subscribe', args=[self.course.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(Subscription.objects.filter(user=self.user, course=self.course).exists())