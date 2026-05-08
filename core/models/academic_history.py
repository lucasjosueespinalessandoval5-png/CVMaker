from django.db import models
from django.conf import settings
import uuid

class AcademicHistory(models.Model):
    academic_history_id = models.AutoField(primary_key=True)
    external_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    institution_name = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    
    degree_id = models.ForeignKey('Degrees', on_delete=models.CASCADE)
    academic_field_id = models.ForeignKey('AcademicField', on_delete=models.CASCADE)
    user_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        db_table = 'academic_history'