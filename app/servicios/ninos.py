"""Lógica de negocio para la entrada del niño y manejo de su avatar."""

from sqlmodel import Session, select

from app.modelos import Clase, Nino

AVATARES = ("colibri", "tortuga", "delfin", "jaguar", "buho", "rana")


def obtener_clase_por_codigo(sesion: Session, codigo: str) -> Clase | None:
    """Busca una clase por su código normalizado en mayúsculas."""
    limpio = codigo.strip().upper()
    if not limpio:
        return None
    return sesion.exec(select(Clase).where(Clase.codigo == limpio)).first()


def listar_ninos_de_clase(sesion: Session, codigo: str) -> list[Nino] | None:
    """Devuelve los niños de una clase ordenados por id, o None si la clase no existe."""
    clase = obtener_clase_por_codigo(sesion, codigo)
    if clase is None:
        return None
    consulta = select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    return list(sesion.exec(consulta).all())


def ingresar_nino(
    sesion: Session, codigo: str, nino_id: int, avatar: str
) -> Nino | None:
    """Valida que el niño pertenezca a la clase, guarda su avatar y lo devuelve."""
    if avatar not in AVATARES:
        return None
    clase = obtener_clase_por_codigo(sesion, codigo)
    if clase is None:
        return None
    nino = sesion.get(Nino, nino_id)
    if nino is None or nino.clase_id != clase.id:
        return None
    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
