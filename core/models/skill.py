from django.db import models
import uuid

class Skill(models.Model):
    skill_id = models.AutoField(primary_key=True)
    external_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    description = models.CharField(max_length=150, unique=True)

    class Meta:
        db_table = 'skill'

    def __str__(self):
        return self.description