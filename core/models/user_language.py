from django.db import models
from django.conf import settings
import uuid

class UserLanguage(models.Model):
    LEVEL_CHOICES = [
        ('BASIC', 'BÃ¡sico'),
        ('INTERMEDIATE', 'Intermedio'),
        ('ADVANCED', 'Avanzado'),
    ]
    user_language_id = models.AutoField(primary_key=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='INTERMEDIATE')
    
    language_id = models.ForeignKey('Language', on_delete=models.CASCADE)
    user_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        db_table = 'users_info_languages'
