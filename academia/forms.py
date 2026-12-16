from django import forms

from .models import Clase


class ClaseForm(forms.ModelForm):
    class Meta:
        model = Clase
        fields = ["codigo", "nombre", "disciplina", "instructor", "dia", "hora_inicio",
                  "cupos", "inscritos", "mensualidad", "fecha_inicio", "activa"]
        widgets = {
            "hora_inicio": forms.TimeInput(format="%H:%M", attrs={"type": "time"}),
            "fecha_inicio": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        }

    def clean(self):
        """Validación propia: no puede haber más inscritos que cupos."""
        datos = super().clean()
        cupos = datos.get("cupos")
        inscritos = datos.get("inscritos")
        if cupos is not None and inscritos is not None and inscritos > cupos:
            self.add_error("inscritos", "Los inscritos no pueden superar los cupos.")
        return datos
