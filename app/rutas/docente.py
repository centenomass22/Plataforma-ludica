"""Rutas REST para la autenticación del docente."""

from fastapi import APIRouter, HTTPException, Request, Response, status

from app.esquemas import DocenteIngresoEntrada, DocenteSalida, FilaReporte
from app.rutas.dependencias import DocenteDep, SesionDep
from app.servicios.docentes import autenticar
from app.servicios.reporte import generar_reporte

router = APIRouter(tags=["Docente"])


@router.post("/api/docente/ingreso", response_model=DocenteSalida)
def ingresar_docente(
    datos: DocenteIngresoEntrada, request: Request, sesion: SesionDep
):
    """Valida las credenciales del docente y guarda su sesión."""
    docente = autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos.",
        )
    request.session["docente_id"] = docente.id
    return DocenteSalida(usuario=docente.usuario)


@router.post("/api/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir_docente(request: Request):
    """Cierra la sesión del docente sin afectar otros datos."""
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/api/reporte", response_model=list[FilaReporte])
def obtener_reporte(_docente: DocenteDep, sesion: SesionDep, alias: str | None = None):
    """Entrega el resumen de progreso por niño, con filtro opcional por alias."""
    return generar_reporte(sesion, alias=alias)
