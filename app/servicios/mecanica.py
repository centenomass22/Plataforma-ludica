"""Regla de negocio aislada para la mecánica Estrellas."""

from sqlmodel import Session, select

from app.modelos import Intento

UMBRAL_TRES_ESTRELLAS = 100
UMBRAL_DOS_ESTRELLAS = 70


def estrellas_por_intento(aciertos: int, total: int) -> int:
    """Calcula las estrellas ganadas (1 a 3) según el porcentaje de aciertos."""
    if total <= 0:
        return 1
    if aciertos * 100 >= UMBRAL_TRES_ESTRELLAS * total:
        return 3
    if aciertos * 100 >= UMBRAL_DOS_ESTRELLAS * total:
        return 2
    return 1


def estrellas_por_actividad(sesion: Session, nino_id: int) -> dict[int, int]:
    """Devuelve el mejor puntaje de estrellas por cada actividad jugada por el niño."""
    intentos = sesion.exec(
        select(Intento).where(Intento.nino_id == nino_id)
    ).all()
    mejores: dict[int, int] = {}
    for intento in intentos:
        obtenidas = estrellas_por_intento(intento.aciertos, intento.total)
        actual = mejores.get(intento.actividad_id, 0)
        if obtenidas > actual:
            mejores[intento.actividad_id] = obtenidas
    return mejores


def total_estrellas(sesion: Session, nino_id: int) -> int:
    """Suma las mejores estrellas obtenidas por el niño en cada actividad."""
    return sum(estrellas_por_actividad(sesion, nino_id).values())


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Hook ejecutado tras registrar un intento; Estrellas se calcula desde intentos."""
    return None


def progreso(sesion: Session, nino_id: int) -> dict:
    """Devuelve el progreso de estrellas por actividad y el total acumulado."""
    mejores = estrellas_por_actividad(sesion, nino_id)
    return {
        "estrellas": {
            str(actividad_id): estrellas
            for actividad_id, estrellas in mejores.items()
        },
        "total": sum(mejores.values()),
    }
