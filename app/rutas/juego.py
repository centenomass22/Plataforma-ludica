"""Rutas REST protegidas para el juego del niño y el registro de intentos."""

from fastapi import APIRouter, HTTPException, status

from app.esquemas import (
    ActividadJuegoSalida,
    IntentoEntrada,
    IntentoSalida,
    RespuestaEntrada,
    RespuestaSalida,
)
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import juego as servicio
from app.servicios import mecanica

router = APIRouter(tags=["Juego"])


@router.get("/api/actividades/{actividad_id}/jugar", response_model=ActividadJuegoSalida)
def jugar_actividad(actividad_id: int, _nino: NinoDep, sesion: SesionDep):
    """Entrega las preguntas de la actividad sin revelar las respuestas correctas."""
    actividad = servicio.obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return actividad


@router.post(
    "/api/actividades/{actividad_id}/respuestas", response_model=RespuestaSalida
)
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaEntrada,
    _nino: NinoDep,
    sesion: SesionDep,
):
    """Evalúa la respuesta del niño en el servidor y entrega retroalimentación."""
    resultado = servicio.evaluar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if resultado is None:
        raise HTTPException(
            status_code=404, detail="Pregunta no encontrada en esta actividad"
        )
    return resultado


@router.post(
    "/api/intentos",
    response_model=IntentoSalida,
    status_code=status.HTTP_201_CREATED,
)
def crear_intento(datos: IntentoEntrada, nino: NinoDep, sesion: SesionDep):
    """Registra el intento finalizado por el niño de la sesión."""
    intento = servicio.registrar_intento(sesion, nino.id, datos)
    if intento is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    mecanica.al_registrar_intento(sesion, nino.id)
    return intento


@router.get("/api/progreso")
def obtener_progreso(nino: NinoDep, sesion: SesionDep):
    """Devuelve el estado de la mecánica Estrellas para el niño de la sesión."""
    return mecanica.progreso(sesion, nino.id)
