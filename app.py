
from flask import Flask, render_template, request
import unicodedata

app = Flask(__name__)

# 10 preguntas de opcion multiple
opcion_multiple = [
    {
        "pregunta": "¿Qué es un framework?",
        "opciones": ["Un videojuego", "Una estructura de trabajo", "Un navegador", "Un sistema operativo"],
        "respuesta": "B"
    },
    {
        "pregunta": "¿En qué lenguaje está desarrollado Flask?",
        "opciones": ["Java", "C++", "Python", "PHP"],
        "respuesta": "C"
    },
    {
        "pregunta": "¿Qué etiqueta se utiliza para crear un enlace en HTML?",
        "opciones": ["<p>", "<a>", "<h1>", "<img>"],
        "respuesta": "B"
    },
    {
        "pregunta": "¿Para qué sirve CSS?",
        "opciones": ["Dar estilo a una página", "Crear bases de datos", "Ejecutar Python", "Guardar archivos"],
        "respuesta": "A"
    },
    {
        "pregunta": "¿Qué comando inicia una aplicación Flask?",
        "opciones": ["app.run()", "app.start()", "flask.open()", "python.start()"],
        "respuesta": "A"
    },
    {
        "pregunta": "¿Qué significa HTML?",
        "opciones": ["HyperText Markup Language", "High Text Machine Language", "Home Tool Markup Language", "Hyper Transfer Main Language"],
        "respuesta": "A"
    },
    {
        "pregunta": "¿Qué función tiene una ruta en Flask?",
        "opciones": ["Cambiar colores", "Definir una dirección de la aplicación", "Crear imágenes", "Borrar código"],
        "respuesta": "B"
    },
    {
        "pregunta": "¿Qué lenguaje se utiliza para dar interactividad a una página web?",
        "opciones": ["CSS", "HTML", "JavaScript", "SQL"],
        "respuesta": "C"
    },
    {
        "pregunta": "¿Qué motor de plantillas utiliza Flask?",
        "opciones": ["Jinja2", "React", "Angular", "Bootstrap"],
        "respuesta": "A"
    },
    {
        "pregunta": "¿Qué herramienta permite editar código?",
        "opciones": ["Paint", "Visual Studio Code", "Calculadora", "WordPad"],
        "respuesta": "B"
    }
]

# 5 preguntas de verdadero o falso
verdadero_falso = [
    {"pregunta": "Flask es un framework de Python.", "respuesta": "Verdadero"},
    {"pregunta": "HTML se utiliza para dar estilos y colores.", "respuesta": "Falso"},
    {"pregunta": "CSS permite diseñar páginas web.", "respuesta": "Verdadero"},
    {"pregunta": "Flask puede crear aplicaciones web.", "respuesta": "Verdadero"},
    {"pregunta": "Jinja2 es un lenguaje de programación independiente.", "respuesta": "Falso"}
]

# 5 preguntas para completar
completar = [
    {"pregunta": "Flask está desarrollado en ______.", "respuesta": "Python"},
    {"pregunta": "El lenguaje que estructura una página web es ______.", "respuesta": "HTML"},
    {"pregunta": "El lenguaje que da estilos es ______.", "respuesta": "CSS"},
    {"pregunta": "El archivo principal de este proyecto se llama ______.", "respuesta": "app.py"},
    {"pregunta": "El motor de plantillas de Flask se llama ______.", "respuesta": "Jinja2"}
]


def limpiar(texto):
    texto = unicodedata.normalize("NFD", texto.lower().strip())
    return "".join(
        letra for letra in texto
        if unicodedata.category(letra) != "Mn"
    )


@app.route("/", methods=["GET", "POST"])
def examen():
    resultado = None

    if request.method == "POST":
        aciertos = 0
        total = 20

        # Revisar opcion multiple
        for i, pregunta in enumerate(opcion_multiple):
            if request.form.get(f"op{i}") == pregunta["respuesta"]:
                aciertos += 1

        # Revisar verdadero o falso
        for i, pregunta in enumerate(verdadero_falso):
            if request.form.get(f"vf{i}") == pregunta["respuesta"]:
                aciertos += 1

        # Revisar completar
        for i, pregunta in enumerate(completar):
            respuesta = request.form.get(f"comp{i}", "")
            if limpiar(respuesta) == limpiar(pregunta["respuesta"]):
                aciertos += 1

        calificacion = (aciertos / total) * 10

        resultado = {
            "aciertos": aciertos,
            "errores": total - aciertos,
            "calificacion": round(calificacion, 1)
        }

    return render_template(
        "index.html",
        opcion_multiple=opcion_multiple,
        verdadero_falso=verdadero_falso,
        completar=completar,
        resultado=resultado
    )


if __name__ == "__main__":
    app.run(debug=True)
