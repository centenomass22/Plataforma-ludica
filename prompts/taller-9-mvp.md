# Taller 9: producto mínimo viable

Curso: Ciencias. Mecánica: Estrellas.

## Entrada del niño

**Objetivo:** implementar la entrada del niño: el niño escribe el código de la clase, elige su alias y su avatar; la aplicación guarda el avatar y abre una sesión firmada con `SessionMiddleware`.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador web con experiencia en FastAPI, Jinja2 y sesiones de Starlette.

## Objetivo
Implementar la entrada del niño: el niño escribe el código de la clase, elige su alias en la lista de niños de esa clase y elige uno de los 6 avatares; la aplicación guarda el avatar y abre una sesión.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/main.py, app/modelos/__init__.py, app/rutas/paginas.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_ingreso_nino.py.

## Restricciones
- SessionMiddleware en app/main.py usando SECRET_KEY.
- nino_actual y SesionDep con Annotated en app/rutas/dependencias.py.
- Lógica en app/servicios/ninos.py, API en app/rutas/ninos.py (tags=["Niños"]) y páginas en app/rutas/paginas.py con plantillas entrar.html y elegir.html.
- No modificar tests.

## Ejemplo
Con la clase CIE401, POST /api/ingreso con {"codigo": "CIE401", "nino_id": 1, "avatar": "jaguar"} responde 200 con {"id": 1, "alias": "Colibri Veloz", "avatar": "jaguar"}, y después GET /api/yo responde lo mismo.
```

**Resultado:** Se implementó la entrada del niño en el primer intento (`35 passed` y `ruff check .` sin errores).
