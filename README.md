# Plataforma lúdica de cursos para niños (v1.0.0)

## Descripción

Aplicación web educativa desarrollada con FastAPI, SQLModel y Jinja2 para el curso **Ciencias** con la mecánica **Estrellas**. Está dirigida a estudiantes de 6 a 10 años, quienes ingresan mediante código de clase, alias y avatar para resolver retos de opción múltiple, y a su docente, quien administra las actividades del curso y consulta el progreso de cada estudiante.

## Funcionalidades

- **H1 — Gestión de actividades:** permite crear, listar, consultar, actualizar y eliminar actividades de Ciencias con preguntas de 3 o 4 opciones mediante la API protegida por sesión docente.
- **H2 — Carga inicial idempotente:** al iniciar con una base de datos vacía, crea una clase de ejemplo (`CIE401`), tres niños ficticios y tres actividades de Ciencias con cinco preguntas cada una sin duplicar registros en reinicios posteriores.
- **H3 — Entrada del niño:** permite al estudiante ingresar con el código de su clase, elegir su alias y seleccionar uno de seis avatares para abrir una sesión firmada.
- **H4 — Pantalla de juego y registro de intentos:** entrega las preguntas sin revelar la respuesta correcta en el navegador, evalúa cada respuesta en el servidor con retroalimentación inmediata y registra cada intento con aciertos, duración y fecha en hora de Colombia.
- **H5 — Mecánica Estrellas:** otorga 3 estrellas con el 100 % de aciertos, 2 estrellas entre 70 % y 99 % y 1 estrella por debajo del 70 %, conservando el mejor resultado por actividad y mostrando el total acumulado.
- **H6 — Reporte de progreso:** permite al docente consultar, filtrar por alias y revisar en tabla el número de intentos, las actividades distintas completadas y el tiempo total de juego de cada estudiante.

## Requisitos

- Python 3.11 o superior
- Git
- Dependencias declaradas en `requirements.txt` (producción) y `requirements-dev.txt` (desarrollo y pruebas)

## Ejecución local

1. Crear y activar el entorno virtual en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar las dependencias de desarrollo:

```powershell
pip install -r requirements-dev.txt
```

3. Definir las variables de entorno `SECRET_KEY` y `DOCENTE_CONTRASENA` en la misma sesión de PowerShell:

```powershell
$env:SECRET_KEY = "[clave secreta para firmar sesiones]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

4. Iniciar el servidor de desarrollo:

```powershell
uvicorn app.main:app --reload
```

La aplicación queda disponible en `http://127.0.0.1:8000` y la documentación interactiva en `http://127.0.0.1:8000/docs`.

## Pruebas

Para ejecutar la revisión de estilo y la suite completa de pruebas automatizadas:

```powershell
ruff check .
```

```powershell
pytest -v
```

## Despliegue

El despliegue en Render se define en `render.yaml`, que instala las dependencias desde `requirements.txt`, inicia la aplicación con Uvicorn, verifica la ruta `/salud` y genera automáticamente la variable `SECRET_KEY`. Antes de publicar o reiniciar el servicio, se debe configurar en la pestaña *Environment* de Render la variable `DOCENTE_CONTRASENA` con la contraseña deseada para crear el usuario docente inicial.

La integración continua se ejecuta en GitHub Actions mediante `.github/workflows/ci.yml` en cada *push* a `main` y en cada *pull request*, verificando `ruff check .`, `pytest -v` y el arranque de la aplicación en `/salud`.

## Dirección pública

https://plataforma-ludica-wvz3.onrender.com

## Limitaciones conocidas

- En Render, la aplicación utiliza SQLite almacenado en un disco temporal; en el plan gratuito, este disco se borra en cada despliegue y al reactivarse el servicio tras una suspensión por inactividad, por lo que los intentos registrados previamente se pierden y tanto el contenido inicial como el usuario docente vuelven a crearse al iniciar.
- El endpoint `GET /api/actividades` es público y expone el campo `respuesta_correcta` para compatibilidad con la consulta administrativa del catálogo.
- Al finalizar una actividad, el número de aciertos de cada intento es enviado por el navegador y validado en el servidor dentro de los límites permitidos (`0 <= aciertos <= total`).
