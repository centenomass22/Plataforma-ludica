"""Consultas agregadas para el reporte de progreso del docente."""

from collections import defaultdict

from sqlmodel import Session, select

from app.esquemas import FilaReporte
from app.modelos import Intento, Nino


def generar_reporte(sesion: Session, alias: str | None = None) -> list[FilaReporte]:
    """Calcula intentos, actividades distintas y tiempo total por cada niño."""
    ninos = sesion.exec(select(Nino).order_by(Nino.alias)).all()
    filtro = alias.strip().lower() if alias else ""
    if filtro:
        ninos = [nino for nino in ninos if filtro in nino.alias.lower()]

    intentos_por_nino: dict[int, list[Intento]] = defaultdict(list)
    for intento in sesion.exec(select(Intento)).all():
        intentos_por_nino[intento.nino_id].append(intento)

    filas: list[FilaReporte] = []
    for nino in ninos:
        intentos_nino = intentos_por_nino.get(nino.id, [])
        filas.append(
            FilaReporte(
                nino_id=nino.id,
                alias=nino.alias,
                avatar=nino.avatar,
                intentos=len(intentos_nino),
                actividades_completadas=len(
                    {intento.actividad_id for intento in intentos_nino}
                ),
                tiempo_juego_segundos=sum(
                    intento.duracion_segundos for intento in intentos_nino
                ),
            )
        )
    return filas
