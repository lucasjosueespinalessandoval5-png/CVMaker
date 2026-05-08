from django.db import models
import uuid

class Languages(models.Model):
    languages_id = models.AutoField(primary_key=True)
    external_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    description = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'languages'

    def __str__(self):
        return self.description