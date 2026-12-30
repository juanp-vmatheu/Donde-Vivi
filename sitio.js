// Muestra en la portada si el local está abierto, con la hora de Honduras.
const APERTURA = 8 * 60 + 30;
const CIERRE = 18 * 60;

function estado(ahora) {
  const campos = Object.fromEntries(
    new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Tegucigalpa", weekday: "short",
      hour: "2-digit", minute: "2-digit", hourCycle: "h23",
    }).formatToParts(ahora).map((p) => [p.type, p.value])
  );
  const minutos = Number(campos.hour) * 60 + Number(campos.minute);
  const dia = campos.weekday;

  if (dia !== "Sun" && minutos >= APERTURA && minutos < CIERRE)
    return { abierto: true, texto: "Abierto hasta las 6:00 p. m." };
  if (dia !== "Sun" && minutos < APERTURA)
    return { abierto: false, texto: "Cerrado. Abrimos hoy a las 8:30 a. m." };
  if (dia === "Sat" || dia === "Sun")
    return { abierto: false, texto: `Cerrado. Abrimos ${dia === "Sun" ? "mañana" : "el lunes"} a las 8:30 a. m.` };
  return { abierto: false, texto: "Cerrado. Abrimos mañana a las 8:30 a. m." };
}

const letrero = document.querySelector("[data-estado]");
function actualizar() {
  const { abierto, texto } = estado(new Date());
  // La hora no se parte entre dos líneas
  letrero.textContent = texto.replace(/(\d) ([ap])\. m\./, "$1\u00a0$2.\u00a0m.");
  letrero.classList.toggle("abierto", abierto);
  letrero.classList.toggle("cerrado", !abierto);
}
actualizar();
setInterval(actualizar, 60_000);

// Marca el día de hoy en el horario
const hoy = new Date(Date.now() - 6 * 3600_000).getUTCDay(); // Honduras es UTC-6 todo el año
document.querySelector(`[data-dias="${hoy === 0 ? "0" : "1-6"}"]`).classList.add("hoy");

// Productos para tocar: se agregan al mensaje, o se quitan si ya estaban.
const formulario = document.querySelector("[data-lista]");
const pedido = formulario.elements.text;
const opciones = formulario.querySelector(".opciones");
const partes = () => pedido.value.split(/[,\n]/).map((p) => p.trim()).filter(Boolean);
const igual = (a, b) => a.toLowerCase() === b.toLowerCase();
function marcar() {
  const lista = partes();
  for (const boton of opciones.children)
    boton.setAttribute("aria-pressed", lista.some((p) => igual(p, boton.textContent)));
}
opciones.addEventListener("click", ({ target }) => {
  const boton = target.closest("button");
  if (!boton) return;
  const lista = partes();
  const resto = lista.filter((p) => !igual(p, boton.textContent));
  pedido.value = (resto.length < lista.length ? resto : [...lista, boton.textContent]).join(", ");
  marcar();
});
pedido.addEventListener("input", marcar);
marcar();
opciones.hidden = false;

// Arma el mensaje de la lista. Si está vacía, abre WhatsApp con un saludo. Sin JavaScript, el formulario igual abre WhatsApp.
formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
  const lista = pedido.value.trim();
  const mensaje = encodeURIComponent(lista ? `Hola, busco esto:\n${lista}` : "Hola, tengo una consulta.");
  window.location.href = `https://wa.me/50432082891?text=${mensaje}`;
});

// Croquis: las rutas se dibujan solas al llegar, y otra vez al tocar "A pie" o "En carro".
const quieto = matchMedia("(prefers-reduced-motion: reduce)");
const croquis = document.querySelector(".croquis");
let enCurso = [];
function dibujar(rutas) {
  enCurso.forEach((a) => a.cancel());
  enCurso = [];
  if (quieto.matches || !croquis.animate) return;
  const animar = (el, pasos, duration, delay, easing) =>
    enCurso.push(el.animate(pasos, { duration, delay, easing, fill: "backwards" }));
  let inicio = 0;
  for (const ruta of rutas) {
    const dura = ruta === "pie" ? 1000 : 1500;
    const trazo = croquis.querySelector(ruta === "pie" ? "#paso .trazo" : '[data-ruta="carro"] .trazo');
    const grupo = croquis.querySelector(`[data-ruta="${ruta}"]`);
    animar(grupo, [{ opacity: 0 }, { opacity: getComputedStyle(grupo).opacity }], 1, inicio, "linear");
    animar(trazo, [{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], dura, inicio, "cubic-bezier(.77, 0, .175, 1)");
    // Cada flecha aparece cuando la línea pasa por ella
    const flechas = [...grupo.querySelectorAll(".flecha")];
    const pasos = ruta === "pie" ? [0.7] : [0.36, 0.52, 0.72];
    flechas.forEach((f, i) => animar(f, [{ opacity: 0 }, { opacity: 1 }], 160, inicio + dura * pasos[i], "ease"));
    inicio += dura * 0.8;
  }
  // El marcador salta cuando la última ruta llega a la tienda
  animar(croquis.querySelector(".pin"), [{ translate: "0 0" }, { translate: "0 -22px", offset: 0.4 }, { translate: "0 0" }], 420, inicio, "ease-in-out");
}
const verRuta = document.querySelectorAll("[data-ver]");
verRuta.forEach((boton) => boton.addEventListener("click", () => {
  const activa = boton.getAttribute("aria-pressed") !== "true";
  verRuta.forEach((b) => b.setAttribute("aria-pressed", activa && b === boton));
  if (activa) croquis.dataset.solo = boton.dataset.ver;
  else delete croquis.dataset.solo;
  dibujar(activa ? [boton.dataset.ver] : ["pie", "carro"]);
}));

// Un producto del estante salta al tocarlo
document.querySelector(".mueble").addEventListener("click", ({ target }) => {
  const producto = target.closest("svg > g");
  if (!producto || quieto.matches || !producto.animate) return;
  producto.getAnimations().forEach((a) => a.id === "salto" && a.cancel());
  producto.animate([{ translate: "0 -20px", offset: 0.35 }, { translate: "0 0", offset: 0.75 }, { translate: "0 -4px", offset: 0.87 }], { id: "salto", duration: 460, easing: "ease-out" });
});

// Al bajar: cada parte entra una sola vez, y el menú marca dónde estás.
if ("IntersectionObserver" in window) {
  document.documentElement.classList.add("animado");
  const entrar = new IntersectionObserver((vistas) => {
    for (const { isIntersecting, target } of vistas) {
      if (!isIntersecting) continue;
      entrar.unobserve(target);
      target.classList.add("visto");
      if (target === croquis) dibujar(["pie", "carro"]);
      if (target.closest(".mueble")) setTimeout(() => target.classList.add("listo"), 1100);
    }
  }, { rootMargin: "0px 0px -12% 0px", threshold: 0.25 });
  [...document.querySelectorAll("[data-entra]"), croquis].forEach((el) => entrar.observe(el));

  const enlaces = new Map([...document.querySelectorAll(".barra nav a")].map((a) => [a.hash.slice(1), a]));
  const lugar = new IntersectionObserver((vistas) => {
    for (const { isIntersecting, target } of vistas) {
      if (isIntersecting) enlaces.get(target.id).setAttribute("aria-current", "true");
      else enlaces.get(target.id).removeAttribute("aria-current");
    }
  }, { rootMargin: "-45% 0px -55% 0px" });
  enlaces.forEach((_, id) => lugar.observe(document.getElementById(id)));
}
