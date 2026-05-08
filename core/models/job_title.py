from django.db import models
import uuid

class JobTitle(models.Model):
    job_title_id = models.AutoField(primary_key=True)
    external_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    description = models.CharField(max_length=150, unique=True)
    
    class Meta:
        db_table = 'job_title'
        verbose_name = 'Puesto de Trabajo'
        verbose_name_plural = 'Puestos de Trabajo'

    def __str__(self):
        return self.description