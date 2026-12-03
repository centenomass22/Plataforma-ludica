# Especificación

## Contexto

Plataforma web lúdica de cursos para niños de 6 a 10 años, enfocada en el curso **Ciencias** con la mecánica **Estrellas**. El docente gestiona actividades y consulta el progreso de sus estudiantes; los niños ingresan con un código de clase de 6 caracteres, su alias y un avatar (sin correo ni contraseña) para resolver actividades de ciencias y acumular estrellas según su desempeño.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, listar, consultar, actualizar y eliminar actividades con sus preguntas, para mantener actualizado el contenido del curso de Ciencias.

**Criterios de aceptación**

- Dado un conjunto válido con título no vacío, orden entero positivo y al menos 5 preguntas (cada una con 3 o 4 opciones y respuesta correcta incluida en esas opciones), cuando el docente envía `POST /api/actividades`, entonces el sistema responde HTTP 201 con la actividad creada y los identificadores asignados.
- Dado un título vacío, menos de 5 preguntas, una pregunta con menos de 3 o más de 4 opciones, o una respuesta correcta que no está entre las opciones, cuando se envía `POST /api/actividades`, entonces el sistema responde HTTP 422 y no guarda la actividad.
- Dado que existen actividades registradas, cuando se consulta `GET /api/actividades`, entonces el sistema responde HTTP 200 con la lista ordenada por el campo `orden` ascendente y con sus preguntas asociadas.
- Dado un identificador inexistente, cuando se consulta, actualiza o elimina en `/api/actividades/{id}`, entonces el sistema responde HTTP 404.

### H2. La plataforma inicia con contenido del curso

Como docente y aprendiz, quiero que la plataforma cargue contenido inicial al arrancar si la base de datos está vacía, para poder usar actividades de Ciencias desde el primer ingreso sin duplicar datos.

**Criterios de aceptación**

- Dado que la base de datos no tiene ninguna clase registrada, cuando inicia la aplicación, entonces se crea exactamente 1 clase con código de 6 caracteres, 3 niños ficticios con alias y avatar válidos (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho` o `rana`), y 3 actividades de Ciencias con 5 preguntas cada una.
- Dado que la base de datos ya contiene al menos una clase, cuando se ejecuta nuevamente la carga inicial o se reinicia la aplicación, entonces no se crean clases, niños ni actividades adicionales.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero ingresar escribiendo el código de mi clase, eligiendo mi alias y seleccionando un avatar, para empezar a jugar sin usar correo electrónico ni contraseña.

**Criterios de aceptación**

- Dado que existe una clase con código de 6 caracteres y 3 niños registrados, cuando el niño ingresa el código válido, selecciona su alias de la lista y elige uno de los 6 avatares (`colibri`, `tortuga`, `delfin`, `jaguar`, `buho`, `rana`), entonces accede al listado de actividades de la clase.
- Dado que el niño ingresa un código de clase que no existe, cuando intenta entrar, entonces el sistema rechaza el ingreso con un mensaje claro y no inicia sesión de juego.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero responder las preguntas de una actividad de Ciencias y recibir confirmación inmediata en cada pregunta, para aprender mientras juego.

**Criterios de aceptación**

- Dado que el niño está resolviendo una actividad, cuando selecciona una de las 3 o 4 opciones de la pregunta, entonces recibe retroalimentación inmediata indicando si acertó o no antes de pasar a la siguiente pregunta.
- Dado que el niño responde la última pregunta de la actividad, cuando finaliza, entonces se registra un intento con sus aciertos, el total de preguntas, la duración en segundos y la fecha.

### H5. La plataforma aplica la regla de la mecánica

Como niño, quiero ganar estrellas según mi porcentaje de aciertos en cada actividad, para saber qué tan bien resolví los retos de Ciencias y mejorar mi puntaje total.

**Criterios de aceptación**

- Dado que el niño acierta el 100 % de las preguntas (por ejemplo, 5 de 5), cuando termina la actividad, entonces obtiene 3 estrellas.
- Dado que el niño acierta entre 70 % y 99 % de las preguntas (por ejemplo, 4 de 5 = 80 %), cuando termina la actividad, entonces obtiene 2 estrellas.
- Dado que el niño acierta menos del 70 % de las preguntas (por ejemplo, 3 de 5 = 60 %), cuando termina la actividad, entonces obtiene 1 estrella (terminar siempre otorga al menos 1 estrella).
- Dado que el niño repite una actividad en la que ya tenía 3 estrellas y obtiene 1 estrella en el nuevo intento, cuando finaliza el intento, entonces se conserva el mejor resultado (3 estrellas) y su total de estrellas sigue siendo la suma de las mejores estrellas por actividad.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero ver el progreso de los niños de la clase, para hacer seguimiento de sus estrellas, aciertos y tiempo de práctica.

**Criterios de aceptación**

- Dado que los niños han completado intentos en las actividades, cuando el docente consulta el progreso, entonces visualiza para cada niño el total de estrellas, las actividades completadas contadas sin repetir y el tiempo total de juego como suma de la duración de los intentos.
- Dado que un niño aún no ha completado intentos, cuando el docente consulta su progreso, entonces sus contadores de estrellas, actividades completadas y tiempo de juego muestran 0.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | CRUD completo de actividades con preguntas de 3 o 4 opciones en `/api/actividades` | H1 |
| RF2 | Carga inicial idempotente de 1 clase, 3 niños y 3 actividades de Ciencias al iniciar | H2 |
| RF3 | Acceso del niño mediante código de 6 caracteres, alias y uno de 6 avatares | H3 |
| RF4 | Evaluación pregunta a pregunta y registro de intentos con aciertos y duración | H4 |
| RF5 | Cálculo de estrellas (3 para 100 %, 2 para 70 %-99 %, 1 para <70 %) conservando el máximo | H5 |
| RF6 | Consulta de progreso por niño con actividades únicas y suma de tiempos | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | API REST con validación Pydantic (HTTP 422 ante datos inválidos) y documentación en `/docs` | Pruebas automatizadas en `tests/aceptacion/test_actividades.py` |
| RNF2 | Persistencia relacional con SQLModel en SQLite leyendo `DATABASE_URL` por defecto | Pruebas con base de datos en memoria y arranque con `uvicorn` |
| RNF3 | Estilo de código limpio y cobertura de pruebas automatizadas antes de cada commit | `ruff check .` sin errores y `pytest -v` en verde |

## Casos límite

- Reiniciar el servidor con base de datos ya poblada no debe duplicar la clase, los niños ni las actividades iniciales.
- Actualizar una actividad mediante `PUT /api/actividades/{id}` reemplaza sus preguntas anteriores sin dejar registros huérfanos.
- Eliminar una actividad mediante `DELETE /api/actividades/{id}` elimina en cascada sus preguntas asociadas.
- Obtener 0 aciertos al finalizar una actividad otorga 1 estrella según la regla mínima de la mecánica.

## Fuera de alcance

- Tipos de actividad distintos a preguntas de opción múltiple con 3 o 4 alternativas (por ejemplo, arrastrar elementos, completar texto libre, mapas táctiles o simuladores interactivos).
- Registro de cuentas con correo o contraseña para niños.
- Sincronización en tiempo real entre múltiples aulas simultáneas.

## Criterios de terminado

- Todas las pruebas automatizadas en `tests/` (incluidas `tests/aceptacion/`) pasan con `pytest -v`.
- `ruff check .` reporta `All checks passed!`.
- La aplicación inicia sin errores y expone las rutas documentadas en `/docs`.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Cuál es la duración máxima permitida para registrar un intento válido? | Se registra la duración positiva en segundos medida desde el inicio hasta el envío del intento. |
| ¿El docente puede reordenar actividades con números no consecutivos? | Sí, el listado ordena por el campo `orden` de menor a mayor sin exigir numeración continua. |
