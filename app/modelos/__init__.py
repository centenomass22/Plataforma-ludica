"""Modelos de base de datos del MVP con SQLModel."""

from datetime import datetime

from sqlalchemy import JSON, Column, DateTime
from sqlmodel import Field, Relationship, SQLModel

from app.servicios.fechas import ahora_colombia


class Clase(SQLModel, table=True):
    """Representa un aula o grupo con código de 6 caracteres."""

    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(max_length=6, unique=True)

    ninos: list["Nino"] = Relationship(back_populates="clase")


class Nino(SQLModel, table=True):
    """Representa un niño participante identificado por alias y avatar."""

    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str
    clase_id: int = Field(foreign_key="clase.id")

    clase: Clase | None = Relationship(back_populates="ninos")
    intentos: list["Intento"] = Relationship(back_populates="nino")


class Actividad(SQLModel, table=True):
    """Representa una actividad de preguntas del curso."""

    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = Field(default="")
    orden: int

    preguntas: list["Pregunta"] = Relationship(
        back_populates="actividad",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )
    intentos: list["Intento"] = Relationship(back_populates="actividad")


class Pregunta(SQLModel, table=True):
    """Representa una pregunta de opción múltiple asociada a una actividad."""

    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(sa_column=Column(JSON))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id")

    actividad: Actividad | None = Relationship(back_populates="preguntas")


class Intento(SQLModel, table=True):
    """Registra el resultado de un niño al completar una actividad."""

    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    actividad_id: int = Field(foreign_key="actividad.id")
    aciertos: int
    total: int
    duracion_segundos: int
    fecha: datetime = Field(
        default_factory=ahora_colombia,
        sa_column=Column(DateTime),
    )

    nino: Nino | None = Relationship(back_populates="intentos")
    actividad: Actividad | None = Relationship(back_populates="intentos")


class Docente(SQLModel, table=True):
    """Representa al docente autenticado para gestionar actividades y ver reportes."""

    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True)
    hash_contrasena: str
