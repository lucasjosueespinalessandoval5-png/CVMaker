from django import forms
from .models.academic_history import AcademicHistory
from .models.degrees import Degree
from .models.work_experiences import WorkExperience
from .models.skill import Skill
from .models.languages import Language
from .models.user_profile import UserProfile
from .models.academic_field import AcademicField
class AcademicHistoryForm(forms.ModelForm):
    """Formulario de historial académico (Paso 2 del wizard)"""
    class Meta:
        model = AcademicHistory
        fields = ['institution_name', 'specialty', 'degree_id', 'academic_field_id',
                  'start_date', 'end_date']
        widgets = {
            'institution_name': forms.TextInput(attrs={'class': 'form-control'}),
            'specialty': forms.TextInput(attrs={'class': 'form-control'}),
            'degree_id': forms.Select(attrs={'class': 'form-select'}),
            'academic_field_id': forms.Select(attrs={'class': 'form-select'}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['degree_id'].queryset = Degree.objects.all()
        self.fields['degree_id'].label = "Grado Académico"
        self.fields['academic_field_id'].queryset = AcademicField.objects.all()
        self.fields['academic_field_id'].label = "Campo Académico"
        self.fields['end_date'].required = False

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and end_date < start_date:
            self.add_error(
                'end_date', 'La fecha de finalización no puede ser anterior a la fecha de inicio')

        return cleaned_data


class WorkExperienceForm(forms.ModelForm):
    """Formulario de experiencia laboral (Paso 3 del wizard)"""
    class Meta:
        model = WorkExperience
        fields = ['enterprise_name', 'job_title_id', 'description', 'achievement',
                  'start_date', 'end_date']
        widgets = {
            'enterprise_name': forms.TextInput(attrs={'class': 'form-control'}),
            'job_title_id': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'achievement': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['job_title_id'].queryset = JobTitle.objects.filter(
            is_active=True)
        self.fields['job_title_id'].label = "Puesto/Título"
        self.fields['end_date'].required = False

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and end_date < start_date:
            self.add_error(
                'end_date', 'La fecha de finalización no puede ser anterior a la fecha de inicio')

        return cleaned_data


class SkillsForm(forms.Form):
    """Formulario de habilidades (Paso 4 del wizard)"""
    skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Habilidades Técnicas"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        pass


class LanguagesForm(forms.Form):
    """Formulario de idiomas (Paso 5 del wizard)"""
    languages = forms.ModelMultipleChoiceField(
        queryset=Language.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Idiomas"
    )
class PersonalInfoForm(forms.Form):
    """Formulario de información personal (Paso 1 del wizard)"""
    first_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    phone = forms.CharField(max_length=20, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['phone', 'address', 'birth_date', 'professional_summary', 'photo', 'linkedin_url', 'github_url',
        'personal_website']    
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class UserRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }        