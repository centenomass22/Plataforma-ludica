"""Lógica de negocio para jugar actividades, validar respuestas y registrar intentos."""

from sqlmodel import Session, select

from app.esquemas import (
    ActividadJuegoSalida,
    IntentoEntrada,
    IntentoSalida,
    PreguntaJuegoSalida,
    RespuestaSalida,
)
from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia
from app.servicios.mecanica import estrellas_por_intento


def obtener_actividad_para_jugar(
    sesion: Session, actividad_id: int
) -> ActividadJuegoSalida | None:
    """Devuelve la actividad con sus preguntas sin incluir la respuesta correcta."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    return ActividadJuegoSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuegoSalida(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
            )
            for pregunta in preguntas
        ],
    )


def evaluar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> RespuestaSalida | None:
    """Verifica en el servidor si la respuesta elegida coincide con la correcta."""
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id,
            Pregunta.actividad_id == actividad_id,
        )
    ).first()
    if pregunta is None:
        return None
    return RespuestaSalida(
        correcta=pregunta.respuesta_correcta == respuesta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


def registrar_intento(
    sesion: Session, nino_id: int, datos: IntentoEntrada
) -> IntentoSalida | None:
    """Guarda un intento del niño con la hora de Colombia y calcula el porcentaje."""
    actividad = sesion.get(Actividad, datos.actividad_id)
    if actividad is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    porcentaje = round(intento.aciertos * 100 / intento.total)
    return IntentoSalida(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=porcentaje,
        estrellas=estrellas_por_intento(intento.aciertos, intento.total),
        fecha=intento.fecha,
    )
