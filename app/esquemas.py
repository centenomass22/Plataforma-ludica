"""Esquemas Pydantic de entrada y salida para la API de actividades y entrada."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

AvatarValido = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class PreguntaEntrada(BaseModel):
    """Datos requeridos para crear o reemplazar una pregunta."""

    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @field_validator("enunciado", "respuesta_correcta")
    @classmethod
    def no_vacio(cls, valor: str) -> str:
        limpio = valor.strip()
        if not limpio:
            raise ValueError("El campo no puede estar vacío.")
        return limpio

    @model_validator(mode="after")
    def validar_respuesta_en_opciones(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar dentro de las opciones.")
        return self


class ActividadEntrada(BaseModel):
    """Datos requeridos para crear o actualizar una actividad."""

    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def titulo_no_vacio(cls, valor: str) -> str:
        limpio = valor.strip()
        if not limpio:
            raise ValueError("El título no puede estar vacío.")
        return limpio


class PreguntaSalida(BaseModel):
    """Representación de una pregunta devuelta por la API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadSalida(BaseModel):
    """Representación de una actividad con sus preguntas devuelta por la API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaSalida]


class IngresoEntrada(BaseModel):
    """Datos enviados por un niño para ingresar a una clase."""

    codigo: str = Field(min_length=1)
    nino_id: int
    avatar: AvatarValido


class NinoSalida(BaseModel):
    """Representación pública de un niño participante."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str
