from celery import shared_task
from django.utils import timezone
from datetime import timedelta


@shared_task
def block_inactive_users():
    """Блокирует пользователей которые не заходили более месяца"""
    from .models import User

    month_ago = timezone.now() - timedelta(days=30)

    # находим пользователей которые не заходили месяц
    inactive_users = User.objects.filter(
        last_login__lt=month_ago,
        is_active=True
    )

    count = inactive_users.count()
    inactive_users.update(is_active=False)

    return f'Заблокировано {count} пользователей'