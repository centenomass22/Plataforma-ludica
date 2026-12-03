"""Rutas REST para gestionar actividades del curso."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.esquemas import ActividadEntrada, ActividadSalida
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])
SesionDep = Annotated[Session, Depends(obtener_sesion)]


@router.get("", response_model=list[ActividadSalida])
def listar(sesion: SesionDep, buscar: str | None = None):
    """Lista las actividades ordenadas por su orden, con filtro opcional por título."""
    return servicio.listar_actividades(sesion, buscar=buscar)


@router.post("", response_model=ActividadSalida, status_code=status.HTTP_201_CREATED)
def crear(datos: ActividadEntrada, sesion: SesionDep):
    """Crea una actividad nueva con sus preguntas."""
    return servicio.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadSalida)
def obtener(actividad_id: int, sesion: SesionDep):
    """Consulta una actividad específica por su identificador."""
    actividad = servicio.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return actividad


@router.put("/{actividad_id}", response_model=ActividadSalida)
def actualizar(actividad_id: int, datos: ActividadEntrada, sesion: SesionDep):
    """Actualiza una actividad y reemplaza sus preguntas."""
    actividad = servicio.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return actividad


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(actividad_id: int, sesion: SesionDep):
    """Elimina una actividad y todas sus preguntas."""
    if not servicio.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
