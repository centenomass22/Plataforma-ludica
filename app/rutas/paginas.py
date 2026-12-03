"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep
from app.servicios.actividades import listar_actividades
from app.servicios.ninos import (
    AVATARES,
    ingresar_nino,
    listar_ninos_de_clase,
    obtener_clase_por_codigo,
)

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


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


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrar(request: Request, aviso: str = ""):
    """Muestra el formulario para escribir el código de la clase."""
    return plantillas.TemplateResponse(
        request,
        "entrar.html",
        {"curso": proyecto.CURSO, "mecanica": proyecto.MECANICA, "aviso": aviso},
    )


@router.post("/entrar")
def enviar_codigo_clase(
    request: Request,
    codigo: Annotated[str, Form()],
):
    """Normaliza el código de la clase a mayúsculas y redirige a elegir alias."""
    limpio = codigo.strip().upper()
    if not limpio:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {
                "curso": proyecto.CURSO,
                "mecanica": proyecto.MECANICA,
                "aviso": "Escribe el código de tu clase.",
            },
        )
    return RedirectResponse(
        url=f"/entrar/{limpio}", status_code=status.HTTP_303_SEE_OTHER
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_elegir(request: Request, codigo: str, sesion: SesionDep):
    """Muestra los alias de la clase y los 6 avatares disponibles."""
    limpio = codigo.strip().upper()
    clase = obtener_clase_por_codigo(sesion, limpio)
    if clase is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {
                "curso": proyecto.CURSO,
                "mecanica": proyecto.MECANICA,
                "aviso": f"No existe una clase con el código {limpio}.",
            },
        )
    ninos = listar_ninos_de_clase(sesion, limpio) or []
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {
            "clase": clase,
            "ninos": ninos,
            "avatares": AVATARES,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "aviso": "",
        },
    )


@router.post("/entrar/{codigo}")
def procesar_eleccion(
    request: Request,
    codigo: str,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[str, Form()],
    sesion: SesionDep,
):
    """Guarda el avatar elegido, abre la sesión del niño y redirige al juego."""
    limpio = codigo.strip().upper()
    nino = ingresar_nino(sesion, limpio, nino_id, avatar)
    if nino is None:
        clase = obtener_clase_por_codigo(sesion, limpio)
        if clase is None:
            return plantillas.TemplateResponse(
                request,
                "entrar.html",
                {
                    "curso": proyecto.CURSO,
                    "mecanica": proyecto.MECANICA,
                    "aviso": f"No existe una clase con el código {limpio}.",
                },
            )
        ninos = listar_ninos_de_clase(sesion, limpio) or []
        return plantillas.TemplateResponse(
            request,
            "elegir.html",
            {
                "clase": clase,
                "ninos": ninos,
                "avatares": AVATARES,
                "curso": proyecto.CURSO,
                "mecanica": proyecto.MECANICA,
                "aviso": "Elige un alias y un avatar válidos.",
            },
        )
    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
