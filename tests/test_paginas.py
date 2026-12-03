"""Pruebas de páginas HTML para el catálogo de actividades."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Pregunta


@pytest.fixture
def sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        yield sesion


@pytest.fixture
def cliente(sesion):
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_pagina_actividades_muestra_actividad_creada(cliente, sesion):
    actividad = Actividad(
        titulo="El sistema solar",
        descripcion="Planetas y estrellas cercanas.",
        orden=1,
    )
    sesion.add(actividad)
    sesion.flush()
    for numero in range(1, 6):
        sesion.add(
            Pregunta(
                enunciado=f"Pregunta {numero} de prueba",
                opciones=["A", "B", "C"],
                respuesta_correcta="A",
                actividad_id=actividad.id,
            )
        )
    sesion.commit()

    respuesta = cliente.get("/actividades")
    assert respuesta.status_code == 200
    assert "El sistema solar" in respuesta.text
    assert "Planetas y estrellas cercanas." in respuesta.text
    assert "5 preguntas" in respuesta.text
