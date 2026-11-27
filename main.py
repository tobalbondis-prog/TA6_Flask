"""
Encargo 3 - Programación Web (Flask)
Aplicación con un menú principal y dos ejercicios:
  - Ejercicio 1: promedio de 3 notas + asistencia -> APROBADO / REPROBADO
  - Ejercicio 2: nombre más largo entre 3 nombres y su cantidad de caracteres
"""
from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)

# Constantes de validación
NOTA_MINIMA = 10
NOTA_MAXIMA = 70
NOTA_APROBACION = 40
ASISTENCIA_MINIMA = 75


# ----------------------------------------------------------------------
# Funciones de lógica
# ----------------------------------------------------------------------
def calcular_promedio(notas):
    """Retorna el promedio de una lista de notas, redondeado a 1 decimal."""
    return round(sum(notas) / len(notas), 1)


def determinar_estado(promedio, asistencia):
    """Aprueba si el promedio es >= 40 y la asistencia es >= 75%."""
    if promedio >= NOTA_APROBACION and asistencia >= ASISTENCIA_MINIMA:
        return "APROBADO"
    return "REPROBADO"


def nombre_mas_largo(nombres):
    """Retorna el nombre con más caracteres y su cantidad de caracteres."""
    mayor = max(nombres, key=len)
    return mayor, len(mayor)


# ----------------------------------------------------------------------
# Rutas
# ----------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio/<int:numero>")
def ir_a_ejercicio(numero):
    """Ruta con parámetro por URL: redirige al ejercicio indicado."""
    if numero == 1:
        return redirect(url_for("ejercicio1"))
    if numero == 2:
        return redirect(url_for("ejercicio2"))
    abort(404)


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    promedio = None
    estado = None
    error = None
    datos = {}

    if request.method == "POST":
        campos = ["nota1", "nota2", "nota3", "asistencia"]
        # Si falta algún campo en la petición, se aborta la conexión
        if any(campo not in request.form for campo in campos):
            abort(400)

        datos = {campo: request.form[campo].strip() for campo in campos}
        try:
            notas = [float(datos["nota1"]), float(datos["nota2"]), float(datos["nota3"])]
            asistencia = float(datos["asistencia"])
        except ValueError:
            error = "Todos los campos deben ser numéricos."
        else:
            if any(n < NOTA_MINIMA or n > NOTA_MAXIMA for n in notas):
                error = f"Las notas deben estar entre {NOTA_MINIMA} y {NOTA_MAXIMA}."
            elif asistencia < 0 or asistencia > 100:
                error = "La asistencia debe estar entre 0 y 100."
            else:
                promedio = calcular_promedio(notas)
                estado = determinar_estado(promedio, asistencia)

    return render_template(
        "ejercicio1.html", promedio=promedio, estado=estado, error=error, datos=datos
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    resultado = None
    cantidad = None
    error = None
    datos = {}

    if request.method == "POST":
        campos = ["nombre1", "nombre2", "nombre3"]
        if any(campo not in request.form for campo in campos):
            abort(400)

        datos = {campo: request.form[campo].strip() for campo in campos}
        nombres = list(datos.values())

        if any(nombre == "" for nombre in nombres):
            error = "Debes ingresar los 3 nombres."
        elif len({nombre.lower() for nombre in nombres}) < 3:
            error = "Los 3 nombres deben ser diferentes."
        else:
            resultado, cantidad = nombre_mas_largo(nombres)

    return render_template(
        "ejercicio2.html", resultado=resultado, cantidad=cantidad, error=error, datos=datos
    )


@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template("error.html", codigo=404, mensaje="Página no encontrada."), 404


@app.errorhandler(400)
def solicitud_invalida(e):
    return render_template("error.html", codigo=400, mensaje="Solicitud inválida."), 400


if __name__ == "__main__":
    app.run(debug=True)
