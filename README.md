# Donde Vivi

Sitio web del negocio. Es HTML, CSS y un poco de JavaScript, sin instalación ni compilación.

- `index.html`: textos y datos del negocio. El teléfono y el horario aparecen varias veces; cámbialos en todas.
- `sitio.js`: aviso de abierto o cerrado (usa el horario de arriba), mensaje de WhatsApp, rutas del croquis y animaciones al bajar.
- `estilos.css`: colores y diseño.
- `img/`: logo, ícono y dibujos. `herramientas/dibujos.py` genera los dibujos; los estantes y el croquis los escribe dentro de `index.html`.
- `fuentes/`: letra Rubik, con licencia libre (OFL).

Para verlo en tu computadora: `python3 -m http.server` y abre `http://localhost:8000`.

## Publicación

Pensado para Cloudflare Pages, conectado a este repositorio, rama `main`, sin comando de compilación y con la raíz como carpeta de salida. Cada cambio fusionado en `main` se publica solo.

La dirección `https://dondevivi.pages.dev` está escrita en `og:image`, dentro de `index.html`. Si la dirección final es otra, cámbiala ahí.
