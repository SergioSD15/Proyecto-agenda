from django import forms
from .models import Users, Tareas, Estados, Prioridades

class UsersForm(forms.ModelForm):
    class Meta:
        model = Users
        fields = ["user", "password"]
        labels = {
            'user': 'Nombre de usuario',
            'password': 'Contraseña',
        }
        widgets = {'password': forms.PasswordInput()}

class TareasForm(forms.ModelForm):
    class Meta:
        model = Tareas 
        fields = ["tarea", "descripcion", "fecha", "prioridad_t"]
        labels = {
            'tarea': 'Nombre',
            'prioridad_t': 'Prioridad', # Aquí defines el nombre exacto que quieres mostrar
        }
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }