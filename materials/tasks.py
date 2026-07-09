from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone


@shared_task
def send_course_update_email(course_id):
    from .models import Course, Subscription
    from datetime import timedelta

    course = Course.objects.get(pk=course_id)

    # проверяем — прошло ли 4 часа с последнего обновления
    four_hours_ago = timezone.now() - timedelta(hours=4)
    if course.updated_at > four_hours_ago:
        # курс обновлялся менее 4 часов назад — не отправляем
        return 'Письма не отправлены — курс обновлялся недавно'

    subscriptions = Subscription.objects.filter(course=course).select_related('user')
    for subscription in subscriptions:
        send_mail(
            subject=f'Обновление курса: {course.title}',
            message=f'Курс "{course.title}" был обновлён!',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[subscription.user.email],
            fail_silently=False,
        )

    return f'Отправлено {subscriptions.count()} писем'