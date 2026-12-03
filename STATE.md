# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Especificación del MVP (`specs/spec.md` y `specs/respuestas-cliente.md`), modelo de datos en SQLModel (`Clase`, `Nino`, `Actividad`, `Pregunta`, `Intento`), API CRUD de `/api/actividades` y carga inicial idempotente de Ciencias (3 actividades, 15 preguntas) terminados con 21 pruebas en verde y `ruff check .` sin errores.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-23 | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-23 | Implementar endpoint GET /api/version | Exponer la versión centralizada desde app/proyecto.py |
| 2026-12-03 | Guardar opciones de Pregunta en columna JSON y validar en esquemas Pydantic | Cumplir el contrato de datos y responder HTTP 422 automáticamente ante entradas inválidas |
| 2026-12-03 | Separar rutas, servicios y esquemas manteniendo lógica en app/servicios/actividades.py | Respetar la arquitectura definida en AGENTS.md y facilitar pruebas unitarias y de aceptación |
| 2026-12-03 | Ejecutar carga inicial idempotente en el lifespan si no hay clases | Asegurar contenido de Ciencias al arrancar incluso cuando Render reinicia el disco |

## Siguiente paso

Taller 9: entrada del niño con código de clase y avatar, pantalla de juego y regla de la mecánica Estrellas.
