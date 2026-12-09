"""Pruebas para la búsqueda de actividades por título."""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.servicios.docentes import crear_docente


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
    crear_docente(sesion, "docente", "clave-de-prueba-123")
    client = TestClient(app)
    respuesta = client.post(
        "/api/docente/ingreso",
        json={"usuario": "docente", "contrasena": "clave-de-prueba-123"},
    )
    assert respuesta.status_code == 200
    yield client
    app.dependency_overrides.clear()


def _preguntas_ejemplo():
    return [
        {
            "enunciado": f"Pregunta {numero} de ciencias",
            "opciones": ["Opción A", "Opción B", "Opción C"],
            "respuesta_correcta": "Opción A",
        }
        for numero in range(1, 6)
    ]


def _crear_actividades_prueba(cliente):
    actividades = [
        {"titulo": "Las partes de la planta", "orden": 1, "preguntas": _preguntas_ejemplo()},
        {"titulo": "Los estados del agua", "orden": 2, "preguntas": _preguntas_ejemplo()},
        {"titulo": "Plantas medicinales", "orden": 3, "preguntas": _preguntas_ejemplo()},
    ]
    for actividad in actividades:
        respuesta = cliente.post("/api/actividades", json=actividad)
        assert respuesta.status_code == 201


def test_buscar_actividades_sin_distinguir_mayusculas(cliente):
    _crear_actividades_prueba(cliente)

    respuesta = cliente.get("/api/actividades?buscar=PLANTA")

    assert respuesta.status_code == 200
    titulos = [actividad["titulo"] for actividad in respuesta.json()]
    assert titulos == ["Las partes de la planta", "Plantas medicinales"]


def test_listar_sin_buscar_devuelve_todas(cliente):
    _crear_actividades_prueba(cliente)

    respuesta = cliente.get("/api/actividades")

    assert respuesta.status_code == 200
    titulos = [actividad["titulo"] for actividad in respuesta.json()]
    assert titulos == [
        "Las partes de la planta",
        "Los estados del agua",
        "Plantas medicinales",
    ]


def test_buscar_sin_coincidencias_devuelve_lista_vacia(cliente):
    _crear_actividades_prueba(cliente)

    respuesta = cliente.get("/api/actividades?buscar=volcanes")

    assert respuesta.status_code == 200
    assert respuesta.json() == []
