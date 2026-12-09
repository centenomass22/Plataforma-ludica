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


## Pantalla de juego

**Objetivo:** implementar la pantalla de juego: el niño ve las actividades, responde las preguntas de una actividad, sabe de inmediato si acertó y, al terminar, se registra su intento con fecha de Colombia.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador web con experiencia en FastAPI, SQLModel, Jinja2 y JavaScript.

## Objetivo
Implementar la pantalla de juego: el niño ve las actividades, responde las preguntas de una actividad, sabe de inmediato si acertó y, al terminar, se registra su intento.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/paginas.py, app/servicios/actividades.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_juego.py.

## Restricciones
- La revisión de cada respuesta la hace el servidor: juego.js nunca recibe la respuesta correcta antes de que el niño responda.
- Lógica en app/servicios/juego.py, rutas API en app/rutas/juego.py (tags=["Juego"]) con dependencia nino_actual.
- Fecha del intento en hora de Colombia con ahora_colombia() en app/servicios/fechas.py y sa_column=Column(DateTime) en Intento.fecha.
- Validaciones del intento en esquema Pydantic y plantillas juego.html y jugar.html.
- No modificar tests ni requirements.txt.

## Ejemplo
Si la pregunta 1, «¿Qué parte de la planta absorbe el agua y los nutrientes del suelo?», tiene la respuesta correcta Raíz, POST /api/actividades/1/respuestas con {"pregunta_id": 1, "respuesta": "Hoja"} responde {"correcta": false, "respuesta_correcta": "Raíz"}.
```

**Resultado:** Se implementó la pantalla de juego y el registro de intentos en el primer intento (`50 passed` y `ruff check .` sin errores).


## Regla de la mecánica

**Objetivo:** implementar la regla de la mecánica Estrellas en `app/servicios/mecanica.py`, exponer `GET /api/progreso`, conectar `al_registrar_intento` en `POST /api/intentos` y mostrar las estrellas en `/juego` y al finalizar `/juego/{id}`.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador backend con experiencia en FastAPI, SQLModel y reglas de juegos educativos.

## Objetivo
Implementar la regla de la mecánica del proyecto, descrita en specs/contrato-mecanica.md, y mostrar su estado al niño en las pantallas del juego.

## Contexto
Lee AGENTS.md, specs/respuestas-cliente.md, specs/contrato-mecanica.md, app/modelos/__init__.py, app/datos_iniciales.py, app/servicios/fechas.py, app/servicios/juego.py, app/rutas/juego.py, app/rutas/paginas.py, app/templates/juego.html, app/templates/jugar.html, app/static/juego.js, tests/aceptacion/conftest.py y el archivo tests/aceptacion/test_mecanica_estrellas.py del proyecto. La prueba es el contrato: si el código y la prueba no coinciden, se corrige el código.

## Restricciones
- La regla va en app/servicios/mecanica.py, con los nombres exactos del contrato y sin depender de FastAPI.
- app/servicios/mecanica.py define al_registrar_intento(sesion, nino_id) y progreso(sesion, nino_id). POST /api/intentos llama a al_registrar_intento después de guardar el intento. GET /api/progreso, en app/rutas/juego.py, devuelve progreso para el niño de la sesión, o 401 sin sesión.
- Las pantallas /juego y /juego/{id} muestran el total de estrellas, las mejores estrellas por actividad con ★ y las estrellas ganadas en el intento.
- No modifiques ningún archivo de la carpeta tests, specs/contrato-mecanica.md ni requirements.txt.

## Ejemplo
Con la mecánica Estrellas, estrellas_por_intento(4, 5) devuelve 2, y al terminar una actividad con 4 de 5 aciertos la pantalla muestra ★★.
```

**Resultado:** Se implementó la mecánica Estrellas en `app/servicios/mecanica.py` junto con `GET /api/progreso` y la visualización de estrellas en `/juego` y `/juego/{id}` (`61 passed` y `ruff check .` sin errores).


## Acceso del docente

**Objetivo:** implementar el acceso del docente con usuario y contraseña almacenada como hash PBKDF2-SHA256, y proteger la creación, edición y eliminación de actividades.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y en seguridad de aplicaciones web.

## Objetivo
Implementar el acceso del docente con usuario y contraseña, y proteger la gestión de actividades para que solo el docente pueda crear, modificar o eliminar actividades.

## Contexto
Lee AGENTS.md, specs/spec.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/actividades.py, app/rutas/paginas.py, app/datos_iniciales.py, app/main.py, .env.example, tests/aceptacion/conftest.py, tests/aceptacion/test_docente.py y tests/aceptacion/test_actividades.py.

## Restricciones
- Hash PBKDF2-SHA256 con 600 000 iteraciones y sal aleatoria de 16 bytes en app/servicios/seguridad.py, comparado con hmac.compare_digest.
- Servicios en app/servicios/docentes.py, dependencia docente_actual en app/rutas/dependencias.py y rutas en app/rutas/docente.py (tags=["Docente"]).
- POST, PUT y DELETE de /api/actividades protegidos con docente_actual.
- Docente inicial creado desde app/datos_iniciales.py usando DOCENTE_CONTRASENA y documentado sin valor en .env.example.
- No modificar tests ni requirements.txt.

## Ejemplo
Sin ingreso, POST /api/actividades responde 401. Después de POST /api/docente/ingreso con {"usuario": "docente", "contrasena": "clave-de-prueba-123"}, la misma petición responde 201.
```

**Resultado:** Se implementó el acceso del docente y la protección de actividades en el primer intento (`73 passed` y `ruff check .` sin errores).


## Reporte de progreso

**Objetivo:** implementar el reporte de progreso para el docente con el total de intentos, actividades distintas completadas, tiempo total de juego y filtro por alias.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador web con experiencia en FastAPI, SQLModel y Jinja2.

## Objetivo
Implementar el reporte de progreso para el docente: por cada niño, cuántos intentos hizo, cuántas actividades distintas completó y cuánto tiempo jugó, con un filtro por alias.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/docente.py, app/rutas/paginas.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_reporte.py.

## Restricciones
- La consulta va en app/servicios/reporte.py; la ruta GET /api/reporte va en app/rutas/docente.py y recibe el docente con docente_actual.
- GET /docente/reporte usa app/templates/reporte.html extendiendo base.html, muestra el tiempo en minutos con un decimal, incluye buscador por alias y botón Salir (POST /docente/salir), y redirige con 303 a /docente/ingreso sin sesión.
- No modificar tests ni requirements.txt.

## Ejemplo
Si Colibrí hizo 3 intentos, de 60, 40 y 50 segundos, en 2 actividades distintas, su fila incluye {"alias": "Colibrí", "intentos": 3, "actividades_completadas": 2, "tiempo_juego_segundos": 150}, y la página muestra 2.5 minutos. GET /api/reporte?alias=tort devuelve solo la fila de Tortuga.
```

**Resultado:** Se implementó `GET /api/reporte` y `/docente/reporte` en el primer intento (`78 passed` y `ruff check .` sin errores).


## Versión 1.0

**Objetivo:** reescribir `README.md` para la versión 1.0 del MVP y actualizar `VERSION`, `STATE.md` y `AGENTS.md`.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como redactor técnico con experiencia en la documentación de proyectos de software.

## Objetivo
Reescribir README.md para la versión 1.0 de la plataforma lúdica, de modo que otra persona pueda entender el producto, ejecutarlo en su equipo y publicarlo.

## Contexto
Lee AGENTS.md, STATE.md, specs/spec.md, specs/respuestas-cliente.md, specs/contrato-mecanica.md, app/proyecto.py, requirements.txt, .env.example, render.yaml y .github/workflows.

## Restricciones
- El README tiene estas secciones, en este orden: Descripción, Funcionalidades, Requisitos, Ejecución local, Pruebas, Despliegue, Dirección pública y Limitaciones conocidas.
- En Limitaciones conocidas se explica la persistencia temporal de SQLite en el plan gratuito de Render, que GET /api/actividades es público y muestra las respuestas correctas, y que los aciertos de cada intento los envía el navegador.
- Cada comando va en un bloque de código y sin contraseñas ni claves reales.
- Lenguaje académico, neutro e impersonal, y solo modifica README.md.
```

**Resultado:** Se redactó `README.md` con las ocho secciones requeridas, se actualizó `VERSION = "1.0.0"` en `app/proyecto.py`, se actualizaron `STATE.md` y `AGENTS.md`, y se mantuvo la suite en verde (`78 passed` y `ruff check .` sin errores).
