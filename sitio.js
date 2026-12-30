// Muestra en la portada si el local está abierto, con la hora de Honduras.
const APERTURA = 8 * 60 + 30;
const CIERRE = 18 * 60;

function estado(ahora) {
  const partes = Object.fromEntries(
    new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Tegucigalpa", weekday: "short",
      hour: "2-digit", minute: "2-digit", hourCycle: "h23",
    }).formatToParts(ahora).map((p) => [p.type, p.value])
  );
  const minutos = Number(partes.hour) * 60 + Number(partes.minute);
  const dia = partes.weekday;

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

// Arma el mensaje de la lista. Si está vacía, abre WhatsApp con un saludo. Sin JavaScript, el formulario igual abre WhatsApp.
document.querySelector("[data-lista]").addEventListener("submit", (evento) => {
  evento.preventDefault();
  const lista = evento.target.elements.text.value.trim();
  const mensaje = encodeURIComponent(lista ? `Hola, busco esto:\n${lista}` : "Hola, tengo una consulta.");
  window.location.href = `https://wa.me/50432082891?text=${mensaje}`;
});
