// GENERADO AUTOMÁTICAMENTE por build.sh — no editar a mano.
// Sirve el React app para rutas virtuales bajo /app/*.
// Los assets estáticos (JS, CSS) los sirve Cloudflare directamente (ver _routes.json).
const REACT_HTML = `<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="Plataforma de capacitación EHS Solutions: accede a tus cursos, exámenes y descarga tu constancia DC-3." />
    <title>Plataforma LMS | EHS Solutions</title>

    <!-- Área privada: no debe indexarse en buscadores -->
    <meta name="robots" content="noindex, nofollow, noarchive" />
    <meta name="googlebot" content="noindex, nofollow" />

    <meta name="theme-color" content="#002855" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <script type="module" crossorigin src="/app/assets/app-CdzLKnVr.js"></script>
    <link rel="stylesheet" crossorigin href="/app/assets/asset-CU3IdVHS.css">
  </head>
  <body>
    <div id="root"></div>
  </body>
</html>`;

export async function onRequest() {
  return new Response(REACT_HTML, {
    status: 200,
    headers: {
      'Content-Type': 'text/html; charset=utf-8',
      'Cache-Control': 'no-cache',
    },
  });
}
