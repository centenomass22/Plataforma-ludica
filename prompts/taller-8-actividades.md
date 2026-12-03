# Taller 8: especificación, modelo de datos y actividades

Curso: Ciencias. Mecánica: Estrellas.

## Especificación

**Objetivo:** redactar `specs/spec.md` con las seis historias del MVP.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como analista de requisitos de software.

## Objetivo
Redactar en specs/spec.md la especificación del MVP de la plataforma, con la estructura que ya tiene ese archivo.

## Contexto
Lee AGENTS.md, specs/spec.md y specs/respuestas-cliente.md. Prevalecen las respuestas exactas del cliente.

## Restricciones
- Incluye exactamente estas seis historias de usuario: H1 a H6.
- Cada historia tiene al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md.
- Todas las actividades son preguntas con 3 o 4 opciones y una respuesta correcta.
- Modifica solo specs/spec.md.

## Ejemplo
H5. Como niño, quiero ganar estrellas según mis aciertos, para saber qué tan bien resolví la actividad.
- Dado que el niño acierta 4 de 5 preguntas, cuando termina la actividad, entonces gana 2 estrellas.
```

**Resultado:** Se redactaron las historias H1 a H6 con criterios verificables usando las reglas exactas de la mecánica Estrellas (100 % -> 3 estrellas, 70-99 % -> 2 estrellas, <70 % -> 1 estrella) y los 6 avatares oficiales.

## Modelo de datos

**Objetivo:** crear los modelos, `app/db.py` y el diagrama entidad-relación.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos en app/modelos/__init__.py, app/db.py, app/main.py y el diagrama erDiagram en specs/plan.md.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato (Clase, Nino, Actividad, Pregunta, Intento).
- Guarda opciones en una columna JSON.
- Lee DATABASE_URL con sqlite:///./plataforma.db por defecto.
- No agregues dependencias ni modifiques tests.

## Ejemplo
Pregunta(enunciado="¿Qué parte de la planta absorbe el agua del suelo?", opciones=["Hoja", "Raíz", "Flor"], respuesta_correcta="Raíz", actividad_id=1)
```

**Resultado:** Se crearon las 5 tablas con SQLModel, la conexión con `DATABASE_URL`, el ciclo de vida en `app/main.py` y el diagrama `erDiagram` en `specs/plan.md`. Todas las pruebas base y `ruff check .` pasaron en verde.

## API de actividades

**Objetivo:** implementar el CRUD de actividades hasta que pasen las pruebas de aceptación.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Implementar la API de actividades de la historia H1: crear, listar, consultar, actualizar y eliminar actividades con sus preguntas, según el contrato.

## Contexto
Lee AGENTS.md, la historia H1 de specs/spec.md, app/modelos/__init__.py, app/db.py, tests/aceptacion/conftest.py y tests/aceptacion/test_actividades.py.

## Restricciones
- La lógica va en app/servicios/actividades.py y las rutas en app/rutas/actividades.py, sin lógica de negocio.
- Las validaciones van en esquemas Pydantic (app/esquemas.py) para responder 422.
- El router usa tags=["Actividades"] y Annotated[Session, Depends(obtener_sesion)].
- No modifiques tests ni agregues dependencias.

## Ejemplo
POST /api/actividades con {"titulo": "Las partes de la planta", "orden": 1, "preguntas": [...]} responde 201 con id en actividad y preguntas.
```

**Resultado:** Se implementaron `app/esquemas.py`, `app/servicios/actividades.py` y `app/rutas/actividades.py` en el primer intento; las 19 pruebas (incluidas las 12 de aceptación) y `ruff check .` pasaron sin errores.

## Contenido inicial

**Objetivo:** cargar 3 actividades de 5 preguntas del curso Ciencias.

**Herramienta y modelo:** Antigravity con modelo Gemini.

**Prompt:**
```markdown
## Rol
Actúa como desarrollador backend y diseñador de contenidos educativos para niños de 6 a 10 años.

## Objetivo
Crear en app/datos_iniciales.py la función cargar_datos_iniciales(sesion), que carga el contenido inicial del curso Ciencias, y llamarla en el ciclo de vida de app/main.py después de crear_tablas().

## Contexto
Lee AGENTS.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py.

## Restricciones
- Carga 1 clase con código de 6 caracteres, 3 niños con alias ficticios y avatares de specs/respuestas-cliente.md, y 3 actividades de Ciencias de 5 preguntas cada una.
- Idempotente: solo carga si no existe ninguna clase.
- No modifiques tests.

## Ejemplo
Actividad 1: "Las partes de la planta". Pregunta: "¿Qué parte de la planta absorbe el agua y los nutrientes del suelo?". Opciones: Hoja, Raíz, Flor. Respuesta correcta: Raíz.
```

**Resultado:** Se implementó `cargar_datos_iniciales(sesion)` con 3 actividades de Ciencias (15 preguntas revisadas sin errores científicos ni lenguaje inadecuado). Las 21 pruebas y `ruff check .` pasaron en verde.
