"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.modelos import Docente, Nino
from app.rutas.dependencias import SesionDep
from app.servicios.actividades import listar_actividades
from app.servicios.docentes import autenticar
from app.servicios.juego import obtener_actividad_para_jugar
from app.servicios.mecanica import progreso
from app.servicios.ninos import (
    AVATARES,
    ingresar_nino,
    listar_ninos_de_clase,
    obtener_clase_por_codigo,
)
from app.servicios.reporte import generar_reporte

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


def _nino_en_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    """Obtiene el niño autenticado en la sesión para las páginas del juego."""
    nino_id = request.session.get("nino_id")
    if nino_id is None:
        return None
    nino = sesion.get(Nino, nino_id)
    if nino is None:
        request.session.pop("nino_id", None)
    return nino


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    """Muestra el saludo, avatar y lista de actividades para el niño en sesión."""
    nino = _nino_en_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    actividades = listar_actividades(sesion)
    estado = progreso(sesion, nino.id)
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": actividades,
            "progreso": estado,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar_actividad(request: Request, actividad_id: int, sesion: SesionDep):
    """Muestra la pantalla interactiva para responder una actividad."""
    nino = _nino_en_sesion(request, sesion)
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    actividad = obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {
            "nino": nino,
            "actividad": actividad,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
        },
    )


@router.post("/salir")
def cerrar_sesion_nino(request: Request):
    """Cierra la sesión del niño desde la pantalla de juego y vuelve a /entrar."""
    request.session.pop("nino_id", None)
    return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_docente_ingreso(request: Request, aviso: str = ""):
    """Muestra el formulario de inicio de sesión para el docente."""
    return plantillas.TemplateResponse(
        request,
        "docente_ingreso.html",
        {"curso": proyecto.CURSO, "mecanica": proyecto.MECANICA, "aviso": aviso},
    )


@router.post("/docente/ingreso")
def procesar_docente_ingreso(
    request: Request,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    sesion: SesionDep,
):
    """Autentica al docente desde el formulario HTML y redirige al reporte."""
    docente = autenticar(sesion, usuario.strip(), contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {
                "curso": proyecto.CURSO,
                "mecanica": proyecto.MECANICA,
                "aviso": "Usuario o contraseña incorrectos.",
            },
        )
    request.session["docente_id"] = docente.id
    return RedirectResponse(
        url="/docente/reporte", status_code=status.HTTP_303_SEE_OTHER
    )


def _docente_en_sesion(request: Request, sesion: SesionDep) -> Docente | None:
    """Obtiene el docente autenticado en la sesión para páginas administrativas."""
    docente_id = request.session.get("docente_id")
    if docente_id is None:
        return None
    docente = sesion.get(Docente, docente_id)
    if docente is None:
        request.session.pop("docente_id", None)
    return docente


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_docente_reporte(
    request: Request, sesion: SesionDep, alias: str | None = None
):
    """Muestra la tabla de progreso por niño y filtro por alias para el docente."""
    docente = _docente_en_sesion(request, sesion)
    if docente is None:
        return RedirectResponse(
            url="/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER
        )
    filas = generar_reporte(sesion, alias=alias)
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {
            "docente": docente,
            "filas": filas,
            "alias": alias or "",
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
        },
    )


@router.post("/docente/salir")
def cerrar_sesion_docente(request: Request):
    """Cierra la sesión del docente desde el reporte y vuelve al ingreso."""
    request.session.pop("docente_id", None)
    return RedirectResponse(
        url="/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
