"""Rutas REST para la entrada y sesión del niño."""

from fastapi import APIRouter, HTTPException, Request, Response, status

from app.esquemas import IngresoEntrada, NinoSalida
from app.rutas.dependencias import NinoDep, SesionDep
from app.servicios import ninos as servicio

router = APIRouter(tags=["Niños"])


@router.get("/api/clases/{codigo}/ninos", response_model=list[NinoSalida])
def listar_ninos(codigo: str, sesion: SesionDep):
    """Lista los niños pertenecientes a una clase según su código."""
    ninos = servicio.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(status_code=404, detail="Clase no encontrada")
    return ninos


@router.post("/api/ingreso", response_model=NinoSalida)
def ingresar(datos: IngresoEntrada, request: Request, sesion: SesionDep):
    """Guarda el avatar elegido por el niño y abre su sesión."""
    nino = servicio.ingresar_nino(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(status_code=404, detail="Clase o niño no encontrado")
    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoSalida)
def yo(nino: NinoDep):
    """Devuelve los datos del niño autenticado en la sesión."""
    return nino


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del niño actual."""
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
