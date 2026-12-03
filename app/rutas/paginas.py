"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session

from app import proyecto
from app.db import obtener_sesion
from app.servicios.actividades import listar_actividades

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)
SesionDep = Annotated[Session, Depends(obtener_sesion)]


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/actividades", response_class=HTMLResponse)
def catalogo_actividades(request: Request, sesion: SesionDep):
    """Muestra al docente el catálogo de actividades del curso."""
    actividades = listar_actividades(sesion)
    return plantillas.TemplateResponse(
        request,
        "actividades.html",
        {
            "actividades": actividades,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
