from django.contrib import admin

from .models import Clase, Disciplina


@admin.register(Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion")
    search_fields = ("nombre",)


@admin.register(Clase)
class ClaseAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre", "disciplina", "instructor", "dia",
                    "hora_inicio", "cupos", "inscritos", "activa")
    list_filter = ("disciplina", "dia", "activa")
    search_fields = ("codigo", "nombre", "instructor")
