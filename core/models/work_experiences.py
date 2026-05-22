from django.db import models
from django.conf import settings

class WorkExperience(models.Model):
    work_experience_id = models.AutoField(primary_key=True)
    enterprise_name = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    achievement = models.TextField(null=True, blank=True)
    job_title_id = models.ForeignKey('JobTitle', on_delete=models.CASCADE)
    user_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
   
    class Meta:
        db_table = 'work_experiences'
 