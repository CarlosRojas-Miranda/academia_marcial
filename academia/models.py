from django.db import models


class Disciplina(models.Model):
    """Tabla secundaria: el arte marcial que se enseña (Wushu, Tai Chi, Sanda...)."""
    nombre = models.CharField(max_length=60, unique=True)
    descripcion = models.TextField("descripción", blank=True)

    class Meta:
        verbose_name = "disciplina"
        verbose_name_plural = "disciplinas"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Clase(models.Model):
    """Tabla principal (tiene el CRUD): cada clase o curso que ofrece la academia."""

    DIAS = [
        ("LU", "Lunes"),
        ("MA", "Martes"),
        ("MI", "Miércoles"),
        ("JU", "Jueves"),
        ("VI", "Viernes"),
        ("SA", "Sábado"),
    ]

    codigo = models.CharField("código", max_length=10, unique=True)
    nombre = models.CharField(max_length=100)
    disciplina = models.ForeignKey(
        Disciplina, on_delete=models.PROTECT, verbose_name="disciplina"
    )
    instructor = models.CharField(max_length=60)
    dia = models.CharField("día", max_length=2, choices=DIAS)
    hora_inicio = models.TimeField("hora de inicio")
    cupos = models.PositiveIntegerField()
    inscritos = models.PositiveIntegerField(default=0)
    mensualidad = models.PositiveIntegerField("mensualidad (CLP)")
    fecha_inicio = models.DateField("fecha de inicio")
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "clase"
        verbose_name_plural = "clases"
        ordering = ["disciplina__nombre", "nombre"]

    def __str__(self):
        return f"{self.codigo} · {self.nombre}"

    def cupos_disponibles(self):
        return max(self.cupos - self.inscritos, 0)

    def esta_llena(self):
        return self.inscritos >= self.cupos
