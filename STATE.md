# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

MVP completo (versión 1.0.0) de la plataforma lúdica para el curso **Ciencias** con la mecánica **Estrellas**: entrada del niño con sesión firmada, pantalla de juego con revisión en el servidor, regla de estrellas aislada en `app/servicios/mecanica.py`, acceso del docente con hash PBKDF2-SHA256, protección de escritura de actividades, reporte de progreso y documentación en `README.md`. Todas las 78 pruebas de `pytest -v` y `ruff check .` pasan sin errores.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-23 | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-23 | Implementar endpoint GET /api/version | Exponer la versión centralizada desde app/proyecto.py |
| 2026-12-03 | Guardar opciones de Pregunta en columna JSON y validar en esquemas Pydantic | Cumplir el contrato de datos y responder HTTP 422 automáticamente ante entradas inválidas |
| 2026-12-03 | Separar rutas, servicios y esquemas manteniendo lógica en app/servicios/actividades.py | Respetar la arquitectura definida en AGENTS.md y facilitar pruebas unitarias y de aceptación |
| 2026-12-03 | Ejecutar carga inicial idempotente en el lifespan si no hay clases | Asegurar contenido de Ciencias al arrancar incluso cuando Render reinicia el disco |
| 2026-12-03 | Manejar sesiones de niño y docente con SessionMiddleware y SECRET_KEY | Mantener identidad entre peticiones mediante cookie firmada sin almacenar claves en el código |
| 2026-12-09 | Evaluar respuestas en el servidor y registrar fecha de intento en hora de Colombia | Evitar que el navegador conozca las respuestas correctas antes de responder y evitar desfase UTC |
| 2026-12-09 | Aislar la mecánica Estrellas en app/servicios/mecanica.py | Desacoplar las reglas del juego del resto de rutas y pruebas |
| 2026-12-09 | Hashear contraseñas del docente con PBKDF2-SHA256 (600 000 iteraciones y sal de 16 bytes) desde DOCENTE_CONTRASENA | Proteger credenciales sin guardar contraseñas en texto plano ni en el repositorio |

## Siguiente paso

Publicar y fusionar las ramas en GitHub, verificar la aplicación en Render, marcar la etiqueta `v1.0` y evaluar las actividades extra opcionales (columna de mecánica en el reporte docente y exportación CSV).
