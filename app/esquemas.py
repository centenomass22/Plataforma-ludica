"""Esquemas Pydantic de entrada y salida para la API de actividades, entrada y juego."""

from datetime import datetime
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


class PreguntaJuegoSalida(BaseModel):
    """Pregunta enviada al navegador durante el juego, sin respuesta correcta."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuegoSalida(BaseModel):
    """Actividad enviada al navegador para jugar, sin respuestas correctas."""

    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaJuegoSalida]


class RespuestaEntrada(BaseModel):
    """Respuesta enviada por el niño para una pregunta de la actividad."""

    pregunta_id: int
    respuesta: str


class RespuestaSalida(BaseModel):
    """Resultado devuelto por el servidor al revisar una respuesta."""

    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    """Datos enviados al finalizar una actividad para registrar el intento."""

    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos_no_superan_total(self) -> "IntentoEntrada":
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas.")
        return self


class IntentoSalida(BaseModel):
    """Representación del intento guardado con su porcentaje calculado."""

    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: int
    estrellas: int
    fecha: datetime


class DocenteIngresoEntrada(BaseModel):
    """Credenciales enviadas por el docente para iniciar sesión."""

    usuario: str = Field(min_length=1)
    contrasena: str = Field(min_length=1)


class DocenteSalida(BaseModel):
    """Información pública del docente autenticado."""

    usuario: str


class FilaReporte(BaseModel):
    """Resumen de progreso de un niño para el reporte del docente."""

    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int
