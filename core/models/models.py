from django.db import models

# 1. Campo Académico
class AcademicField(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

# 2. Títulos/Grados
class Degrees(models.Model):
    name = models.CharField(max_length=100)

# 3. Idiomas
class Languages(models.Model):
    name = models.CharField(max_length=50)

# 4. Habilidades
class Skill(models.Model):
    name = models.CharField(max_length=100)

# 5. Historial Académico
class AcademicHistory(models.Model):
    institution = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

# 6. Idioma del Usuario (Relación)
class UserLanguage(models.Model):
    level = models.CharField(max_length=50)

# 7. Habilidad del Usuario (Relación)
class UserSkill(models.Model):
    years_of_experience = models.IntegerField()

# 8. Experiencia Laboral
class WorkExperiences(models.Model):
    company = models.CharField(max_length=150)
    position = models.CharField(max_length=100)
    description = models.TextField()

# 9. Perfil de Usuario
class UserProfile(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()