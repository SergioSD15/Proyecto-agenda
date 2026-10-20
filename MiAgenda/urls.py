from django.urls import path
from . import views
urlpatterns=[
    path("", views.main, name='main'),
    path("registro/", views.create_user),
    path("inicio-sesion/", views.login, name="inicio-sesion"),
    path("tareas/", views.lista_tareas, name='tareas'),
    path("tareas/crear/", views.create_tarea, name='crear'),
    path('tareas/detalles/<int:id>/', views.details, name="detalles"),
    path('tareas/detalles/<int:id>/', views.mod_estado),
    path("tareas/detalles/<int:id>/editar/", views.editar_tarea),
    path("tareas/eliminar/<int:id>/", views.delete),
    path("logout/", views.logout),
]