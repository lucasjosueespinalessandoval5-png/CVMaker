from django.db import models
from django.conf import settings

class UserSkill(models.Model):
    user_skill_id = models.AutoField(primary_key=True)
    proficiency_level = models.IntegerField(default=3)
    
    skill_id = models.ForeignKey('Skill', on_delete=models.CASCADE)
    user_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        db_table = 'users_skills'