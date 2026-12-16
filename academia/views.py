from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ClaseForm
from .models import Clase, Disciplina


def guardar_en_historial(request, texto):
    """Sesión: guarda las 3 últimas acciones del usuario en request.session."""
    historial = request.session.get("historial", [])
    historial.insert(0, texto)
    request.session["historial"] = historial[:3]


# R · Leer: lista de clases con búsqueda, filtro por disciplina y resumen.
# Es pública: sin sesión se puede mirar, pero no cambiar.
def lista(request):
    clases = Clase.objects.select_related("disciplina")

    buscar = request.GET.get("q", "").strip()
    if buscar:
        clases = clases.filter(Q(nombre__icontains=buscar) | Q(instructor__icontains=buscar))

    disciplina_id = request.GET.get("disciplina", "")
    if disciplina_id.isdigit():
        clases = clases.filter(disciplina_id=int(disciplina_id))

    contexto = {
        "clases": clases,
        "disciplinas": Disciplina.objects.all(),
        "buscar": buscar,
        "disciplina_id": disciplina_id,
        "total_clases": clases.count(),
        "total_cupos_libres": sum(c.cupos_disponibles() for c in clases),
        "clases_llenas": sum(1 for c in clases if c.esta_llena()),
        # Sesión: lo que guardaron crear, editar y eliminar
        "historial": request.session.get("historial", []),
    }
    return render(request, "academia/lista.html", contexto)


# C · Crear: formulario vacío (GET) y guardar (POST)
@login_required
def crear(request):
    if request.method == "POST":
        form = ClaseForm(request.POST)
        if form.is_valid():
            clase = form.save()
            guardar_en_historial(request, f"Creaste la clase «{clase.nombre}».")
            return redirect("lista")
    else:
        form = ClaseForm()
    return render(request, "academia/clase_form.html", {"form": form, "titulo": "Nueva clase"})


# U · Actualizar: el mismo formulario con los datos de la clase
@login_required
def editar(request, id):
    clase = get_object_or_404(Clase, id=id)
    if request.method == "POST":
        form = ClaseForm(request.POST, instance=clase)
        if form.is_valid():
            form.save()
            guardar_en_historial(request, f"Editaste la clase «{clase.nombre}».")
            return redirect("lista")
    else:
        form = ClaseForm(instance=clase)
    return render(request, "academia/clase_form.html",
                  {"form": form, "titulo": f"Editar {clase.nombre}"})


# D · Eliminar: pide confirmación (GET) y borra (POST)
@login_required
def eliminar(request, id):
    clase = get_object_or_404(Clase, id=id)
    if request.method == "POST":
        nombre = clase.nombre          # se guarda antes de borrar
        clase.delete()
        guardar_en_historial(request, f"Eliminaste la clase «{nombre}».")
        return redirect("lista")
    return render(request, "academia/clase_eliminar.html", {"clase": clase})


# Registro: crea una cuenta nueva e inicia la sesión
def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("lista")
    else:
        form = UserCreationForm()
    return render(request, "academia/registro.html", {"form": form})
