"""Carga inicial idempotente de clase, niños ficticios, actividades y docente."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_CIENCIAS = [
    {
        "titulo": "Las partes de la planta",
        "descripcion": "Identifica la función de cada parte de la planta en la naturaleza.",
        "orden": 1,
        "preguntas": [
            {
                "enunciado": "¿Qué parte de la planta absorbe el agua y los nutrientes del suelo?",
                "opciones": ["Hoja", "Raíz", "Flor"],
                "respuesta_correcta": "Raíz",
            },
            {
                "enunciado": "¿En qué parte de la planta se produce alimento con la luz del sol?",
                "opciones": ["Raíz", "Hoja", "Semilla"],
                "respuesta_correcta": "Hoja",
            },
            {
                "enunciado": "¿Qué parte sostiene las hojas y transporta el agua hacia arriba?",
                "opciones": ["Tallo", "Fruto", "Raíz"],
                "respuesta_correcta": "Tallo",
            },
            {
                "enunciado": "¿Qué parte guarda las semillas para formar nuevas plantas?",
                "opciones": ["Tallo", "Hoja", "Fruto"],
                "respuesta_correcta": "Fruto",
            },
            {
                "enunciado": "¿Qué parte colorida atrae insectos y ayuda a la reproducción?",
                "opciones": ["Flor", "Raíz", "Tallo"],
                "respuesta_correcta": "Flor",
            },
        ],
    },
    {
        "titulo": "Los estados del agua",
        "descripcion": "Descubre cómo cambia el agua entre sólido, líquido y gaseoso.",
        "orden": 2,
        "preguntas": [
            {
                "enunciado": "¿En qué estado está el agua cuando forma un cubo de hielo?",
                "opciones": ["Líquido", "Sólido", "Gaseoso"],
                "respuesta_correcta": "Sólido",
            },
            {
                "enunciado": "¿En qué estado está el agua que bebemos de un vaso?",
                "opciones": ["Sólido", "Líquido", "Gaseoso"],
                "respuesta_correcta": "Líquido",
            },
            {
                "enunciado": "¿En qué estado está el agua cuando sale como vapor al hervir?",
                "opciones": ["Sólido", "Líquido", "Gaseoso"],
                "respuesta_correcta": "Gaseoso",
            },
            {
                "enunciado": "¿Qué ocurre cuando el hielo se calienta y pasa a líquido?",
                "opciones": ["Se derrite", "Se congela", "Se solidifica"],
                "respuesta_correcta": "Se derrite",
            },
            {
                "enunciado": "¿Cómo se llama el paso del agua líquida a vapor por el calor?",
                "opciones": ["Congelación", "Evaporación", "Fusión"],
                "respuesta_correcta": "Evaporación",
            },
        ],
    },
    {
        "titulo": "Animales y su hábitat",
        "descripcion": "Explora cómo respiran, nacen y se alimentan distintos animales.",
        "orden": 3,
        "preguntas": [
            {
                "enunciado": "¿Cuál de estos animales respira bajo el agua usando branquias?",
                "opciones": ["Pez", "Perro", "Águila"],
                "respuesta_correcta": "Pez",
            },
            {
                "enunciado": "¿Cuál de estos animales nace de un huevo y tiene plumas?",
                "opciones": ["Gato", "Gallina", "Delfín"],
                "respuesta_correcta": "Gallina",
            },
            {
                "enunciado": "¿Qué gas del aire necesitan los seres vivos para respirar?",
                "opciones": ["Plástico", "Oxígeno", "Arena"],
                "respuesta_correcta": "Oxígeno",
            },
            {
                "enunciado": "¿Cuál de estos animales es un mamífero que vive en el océano?",
                "opciones": ["Delfín", "Tiburón", "Sardina"],
                "respuesta_correcta": "Delfín",
            },
            {
                "enunciado": "¿Cómo se llaman los animales que solo se alimentan de plantas?",
                "opciones": ["Carnívoros", "Herbívoros", "Omnívoros"],
                "respuesta_correcta": "Herbívoros",
            },
        ],
    },
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Inserta datos iniciales de Ciencias solo si no existe ninguna clase."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Ciencias 4A", codigo="CIE401")
    sesion.add(clase)
    sesion.flush()

    ninos = [
        Nino(alias="Colibri Veloz", avatar="colibri", clase_id=clase.id),
        Nino(alias="Tortuga Sabia", avatar="tortuga", clase_id=clase.id),
        Nino(alias="Jaguar Curioso", avatar="jaguar", clase_id=clase.id),
    ]
    sesion.add_all(ninos)

    for datos_act in ACTIVIDADES_CIENCIAS:
        actividad = Actividad(
            titulo=datos_act["titulo"],
            descripcion=datos_act["descripcion"],
            orden=datos_act["orden"],
        )
        sesion.add(actividad)
        sesion.flush()
        for datos_preg in datos_act["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=datos_preg["enunciado"],
                    opciones=datos_preg["opciones"],
                    respuesta_correcta=datos_preg["respuesta_correcta"],
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el usuario docente inicial con DOCENTE_CONTRASENA si no existe ninguno."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena:
        return
    if sesion.exec(select(Docente)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)
