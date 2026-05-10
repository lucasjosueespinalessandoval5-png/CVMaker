import json
import uuid
from pathlib import Path
from django.core.management.base import BaseCommand
from django.db import connection
from django.utils import timezone
from core.models import (
    AcademicField,
    Degree,
    JobTitle,
    Language,
    Skill
)

class Command(BaseCommand):
    help = 'Carga datos semilla para catÃ¡logos'

    FIXTURES = {
        'academic_fields': AcademicField,
        'degrees': Degree,
        'job_titles': JobTitle,
        'languages': Language,
        'skills': Skill,
    }

    TABLES = [
        'academic_field',
        'Degree',
        'job_title',
        'Language',
        'skill'
    ]

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Elimina datos antes de cargar'
        )

    def handle(self, *args, **options):
        has_errors = False

        if options['force']:
            self.clear_all_catalogs()

        self.stdout.write(
            self.style.SUCCESS('=== CARGANDO SEEDS ===')
        )

        for fixture_name, model_class in self.FIXTURES.items():
            try:
                self.load_fixture(fixture_name, model_class)
                self.stdout.write(
                    self.style.SUCCESS(f'âœ“ {fixture_name} cargado correctamente')
                )
            except Exception as e:
                has_errors = True
                self.stdout.write(
                    self.style.ERROR(f'X Error al cargar {fixture_name}: {str(e)}')
                )

        if has_errors:
            self.stdout.write(self.style.ERROR('=== SEEDS TERMINADOS CON ERRORES ==='))
        else:
            self.stdout.write(self.style.SUCCESS('=== SEEDS CARGADOS CORRECTAMENTE ==='))

        self.show_summary()

    def load_fixture(self, fixture_name, model_class):
        fixture_path = Path(f'core/fixtures/{fixture_name}.json')

        with open(fixture_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        now = timezone.now()
        objects = []

        for item in data:
            fields = item.get('fields', {}).copy()

            if hasattr(model_class, 'external_id'):
                fields['external_id'] = uuid.uuid4()

            if hasattr(model_class, 'created_at'):
                fields['created_at'] = now

            if hasattr(model_class, 'updated_at'):
                fields['updated_at'] = now

            obj = model_class(**fields)
            objects.append(obj)

        model_class.objects.bulk_create(objects)

    def clear_all_catalogs(self):
        self.stdout.write(self.style.WARNING('=== LIMPIANDO DATOS ==='))

        Skill.objects.all().delete()
        Language.objects.all().delete()
        JobTitle.objects.all().delete()
        Degree.objects.all().delete()
        AcademicField.objects.all().delete()

        with connection.cursor() as cursor:
            for table in self.TABLES:
                try:
                    cursor.execute(f"DBCC CHECKIDENT ('{table}', RESEED, 0)")
                except Exception:
                    pass

        self.stdout.write(self.style.SUCCESS('âœ“ Datos eliminados correctamente'))

    def show_summary(self):
        self.stdout.write('\n--- RESUMEN ---')
        self.stdout.write(f'Academic Fields: {AcademicField.objects.count()}')
        self.stdout.write(f'Degree: {Degree.objects.count()}')
        self.stdout.write(f'Job Titles: {JobTitle.objects.count()}')
        self.stdout.write(f'Language: {Language.objects.count()}')
        self.stdout.write(f'Skills: {Skill.objects.count()}')

        self.stdout.write('\n--- UUIDs GENERADOS ---')
        
        field = AcademicField.objects.first()
        if field:
            self.stdout.write(f'AcademicField UUID: {field.external_id}')

        job = JobTitle.objects.first()
        if job:
            self.stdout.write(f'JobTitle UUID: {job.external_id}')
            
        self.stdout.write('-----------------------')
