import re
from rest_framework.serializers import ValidationError


def validate_youtube_url(value):
    """Разрешаем только ссылки на youtube.com"""
    if value:
        pattern = r'https?://(www\.)?youtube\.com'
        if not re.match(pattern, value):
            raise ValidationError('Разрешены только ссылки на youtube.com')
    return value