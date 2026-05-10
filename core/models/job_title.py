from django.db import models
import uuid

class JobTitle(models.Model):
    external_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    name = models.CharField(max_length=150, unique=True, verbose_name='Nombre del puesto')
    description = models.TextField(blank=True, null=True, verbose_name='Descripcion')
    is_activate = models.BooleanField(default=True, verbose_name='Activo')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'job_titles'

    def __str__(self):
        return self.name
