/* ============================================================
   Braccis - proteccion contra copias
   ------------------------------------------------------------
   Si otra pagina mete este sitio adentro suyo (en un marco o
   "iframe") para hacerse pasar por Braccis, el sitio se esconde
   y trata de salirse del marco.

   Hace falta porque GitHub Pages no deja mandar la cabecera que
   evita esto. En Cloudflare ya lo hace el archivo _headers.

   Se carga en el <head>, antes que nada, para que no llegue a
   verse ni un instante. No va en main.js para no romper la
   version de una sola pagina (herramientas/armar_link.py), que
   justamente se muestra adentro de un marco.
   ============================================================ */

if (window.top !== window.self) {
  document.documentElement.style.display = "none";
  try {
    window.top.location.href = window.self.location.href;
  } catch (e) { /* no lo dejan salir: queda escondido */ }
}
