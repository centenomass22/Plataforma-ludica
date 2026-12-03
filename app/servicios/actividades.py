"""Lógica de negocio para gestionar actividades y sus preguntas."""

from sqlalchemy.orm import selectinload
from sqlmodel import Session, col, delete, select

from app.esquemas import ActividadEntrada, PreguntaEntrada
from app.modelos import Actividad, Pregunta


def _agregar_preguntas(
    sesion: Session, actividad_id: int, preguntas: list[PreguntaEntrada]
) -> None:
    """Inserta las preguntas asociadas a una actividad."""
    for pregunta in preguntas:
        sesion.add(
            Pregunta(
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
                actividad_id=actividad_id,
            )
        )


def listar_actividades(
    sesion: Session, buscar: str | None = None
) -> list[Actividad]:
    """Devuelve las actividades ordenadas por el campo orden, filtradas opcionalmente por título."""
    consulta = select(Actividad).options(selectinload(Actividad.preguntas))
    if buscar and buscar.strip():
        termino = buscar.strip()
        consulta = consulta.where(col(Actividad.titulo).ilike(f"%{termino}%"))
    consulta = consulta.order_by(Actividad.orden, Actividad.id)
    return list(sesion.exec(consulta).all())


def obtener_actividad(sesion: Session, actividad_id: int) -> Actividad | None:
    """Busca una actividad por su identificador junto con sus preguntas."""
    consulta = (
        select(Actividad)
        .where(Actividad.id == actividad_id)
        .options(selectinload(Actividad.preguntas))
    )
    return sesion.exec(consulta).first()


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> Actividad:
    """Crea una actividad nueva junto con sus preguntas."""
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()
    _agregar_preguntas(sesion, actividad.id, datos.preguntas)
    sesion.commit()
    return obtener_actividad(sesion, actividad.id)


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> Actividad | None:
    """Actualiza los datos de una actividad y reemplaza todas sus preguntas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    sesion.exec(delete(Pregunta).where(Pregunta.actividad_id == actividad_id))
    sesion.flush()
    _agregar_preguntas(sesion, actividad_id, datos.preguntas)
    sesion.commit()
    sesion.expire_all()
    return obtener_actividad(sesion, actividad_id)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    """Elimina una actividad y sus preguntas asociadas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False
    sesion.exec(delete(Pregunta).where(Pregunta.actividad_id == actividad_id))
    sesion.delete(actividad)
    sesion.commit()
    return True
