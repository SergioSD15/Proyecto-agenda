from django.db import models

# Create your models here.
class Users(models.Model):
    user = models.CharField(max_length=15)
    password = models.CharField(max_length=255)
    def __str__(self):
        return self.user

class Estados(models.Model):
    estado = models.CharField(max_length=15)
    def __str__(self):
       return self.estado

class Prioridades(models.Model):
    prioridad = models.CharField(max_length=5)
    def __str__(self):
        return self.prioridad

class Tareas(models.Model):
    tarea = models.CharField(max_length=20)
    descripcion = models.CharField(max_length=25)
    fecha = models.DateField()
    
    user_t = models.ForeignKey(Users, on_delete=models.PROTECT, related_name="user_u")
    estado_t = models.ForeignKey(Estados, on_delete=models.PROTECT, related_name="estado_e")
    prioridad_t = models.ForeignKey(Prioridades, on_delete=models.PROTECT,related_name="prioridad_p")