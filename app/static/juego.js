(() => {
  const zona = document.getElementById("zona-juego");
  if (!zona) return;

  const actividadId = Number(zona.dataset.actividadId);
  const etiqueta = document.getElementById("progreso-pregunta");
  const enunciado = document.getElementById("enunciado-pregunta");
  const opcionesEl = document.getElementById("opciones-pregunta");
  const feedbackEl = document.getElementById("feedback-pregunta");
  const botonSiguiente = document.getElementById("boton-siguiente");
  const resumenEl = document.getElementById("resumen-juego");
  const tarjetaPregunta = document.getElementById("tarjeta-pregunta");

  let preguntas = [];
  let indice = 0;
  let aciertos = 0;
  let inicioMs = Date.now();

  function mostrarPregunta() {
    const pregunta = preguntas[indice];
    etiqueta.textContent = `PREGUNTA ${indice + 1} DE ${preguntas.length}`;
    enunciado.textContent = pregunta.enunciado;
    feedbackEl.textContent = "";
    feedbackEl.className = "feedback-reto";
    botonSiguiente.hidden = true;
    opcionesEl.innerHTML = "";

    pregunta.opciones.forEach((opcion) => {
      const boton = document.createElement("button");
      boton.type = "button";
      boton.className = "opcion-reto";
      boton.textContent = opcion;
      boton.addEventListener("click", () => enviarRespuesta(pregunta.id, opcion, boton));
      opcionesEl.appendChild(boton);
    });
  }

  async function enviarRespuesta(preguntaId, opcion, botonElegido) {
    const botones = opcionesEl.querySelectorAll("button");
    botones.forEach((b) => {
      b.disabled = true;
    });

    const resp = await fetch(`/api/actividades/${actividadId}/respuestas`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pregunta_id: preguntaId, respuesta: opcion }),
    });

    if (resp.status === 401) {
      window.location.href = "/entrar";
      return;
    }

    const resultado = await resp.json();
    if (resultado.correcta) {
      aciertos += 1;
      botonElegido.classList.add("correcta");
      feedbackEl.textContent = "¡Muy bien!";
      feedbackEl.className = "feedback-reto correcto";
    } else {
      botones.forEach((b) => {
        if (b.textContent === resultado.respuesta_correcta) {
          b.classList.add("correcta");
        }
      });
      feedbackEl.textContent = `Respuesta correcta: ${resultado.respuesta_correcta}`;
      feedbackEl.className = "feedback-reto";
    }

    botonSiguiente.textContent =
      indice + 1 < preguntas.length ? "Siguiente pregunta" : "Ver resultado";
    botonSiguiente.hidden = false;
  }

  async function finalizarActividad() {
    const duracionSegundos = Math.max(0, Math.round((Date.now() - inicioMs) / 1000));
    const resp = await fetch("/api/intentos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        actividad_id: actividadId,
        aciertos,
        total: preguntas.length,
        duracion_segundos: duracionSegundos,
      }),
    });

    if (resp.status === 401) {
      window.location.href = "/entrar";
      return;
    }

    const intento = await resp.json();
    tarjetaPregunta.hidden = true;
    resumenEl.hidden = false;
    const estrellasTexto = "★".repeat(intento.estrellas);
    const etiquetaEstrellas = intento.estrellas === 1 ? "estrella" : "estrellas";
    document.getElementById("estrellas-resultado").textContent =
      `${estrellasTexto} (${intento.estrellas} ${etiquetaEstrellas})`;
    document.getElementById("texto-resultado").textContent =
      `Lograste ${intento.aciertos} de ${intento.total} aciertos (${intento.porcentaje}%).`;
  }

  botonSiguiente.addEventListener("click", () => {
    indice += 1;
    if (indice < preguntas.length) {
      mostrarPregunta();
    } else {
      finalizarActividad();
    }
  });

  async function iniciar() {
    const resp = await fetch(`/api/actividades/${actividadId}/jugar`);
    if (resp.status === 401) {
      window.location.href = "/entrar";
      return;
    }
    if (!resp.ok) {
      enunciado.textContent = "No se pudo cargar esta actividad.";
      return;
    }
    const datos = await resp.json();
    preguntas = datos.preguntas || [];
    inicioMs = Date.now();
    if (preguntas.length === 0) {
      enunciado.textContent = "Esta actividad aún no tiene preguntas.";
      return;
    }
    mostrarPregunta();
  }

  iniciar();
})();
