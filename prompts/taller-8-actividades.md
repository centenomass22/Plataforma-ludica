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
