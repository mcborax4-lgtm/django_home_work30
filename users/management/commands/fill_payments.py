from django.core.management.base import BaseCommand
from django.utils import timezone
from users.models import User, Payment
from materials.models import Course, Lesson


class Command(BaseCommand):
    help = 'Заполняет таблицу платежей тестовыми данными'

    def handle(self, *args, **options):
        # Берём первого пользователя и первый курс/урок
        user = User.objects.first()
        course = Course.objects.first()
        lesson = Lesson.objects.first()

        if not user:
            self.stdout.write('Сначала создай пользователя!')
            return

        Payment.objects.create(
            user=user,
            payment_date=timezone.now().date(),
            course=course,
            amount=5000,
            payment_method='transfer'
        )

        Payment.objects.create(
            user=user,
            payment_date=timezone.now().date(),
            lesson=lesson,
            amount=1000,
            payment_method='cash'
        )

        self.stdout.write(self.style.SUCCESS('Платежи успешно добавлены!'))