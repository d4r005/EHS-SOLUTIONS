# Guía SEO — EHS Solutions

Dominio canónico: **https://ehs-solutions.online**

## Lo que ya quedó implementado en el código

| Elemento | Archivo | Estado |
|---|---|---|
| `robots.txt` con sitemap y bloqueo de `/app/` y `/api/` | `robots.txt` | ✅ |
| `sitemap.xml` con imagen | `sitemap.xml` | ✅ |
| Title y meta description optimizados | `index.html` | ✅ |
| Canonical, robots, googlebot | `index.html` | ✅ |
| Open Graph (WhatsApp, Facebook, LinkedIn) | `index.html` | ✅ |
| Twitter/X Card | `index.html` | ✅ |
| Geo tags para SEO local (El Carmen, N.L.) | `index.html` | ✅ |
| JSON-LD: EducationalOrganization + LocalBusiness | `index.html` | ✅ |
| JSON-LD: WebSite | `index.html` | ✅ |
| JSON-LD: FAQPage (5 preguntas) | `index.html` | ✅ |
| JSON-LD: BreadcrumbList | `index.html` | ✅ |
| JSON-LD: catálogo con los 14 cursos | `index.html` | ✅ |
| Catálogo de cursos visible sin JavaScript | `index.html` | ✅ |
| Favicons 32/48 + apple-touch-icon + 192/512 | `seo_icons/` | ✅ |
| `site.webmanifest` | `site.webmanifest` | ✅ |
| Imagen de vista previa 1200×630 | `og-image.png` | ✅ |
| `noindex` en la app privada `/app/*` | `frontend/lms/index.html` | ✅ |
| Headers de seguridad y caché | `_headers` | ✅ |
| hreflang es-MX | `index.html` | ✅ |

`build.sh` copia todos estos archivos a `dist/` automáticamente.

---

## Pendiente 1 — Arreglar `www.ehs-solutions.online`

Actualmente `https://www.ehs-solutions.online` responde **error 522** (Cloudflare no encuentra origen).
Esto resta autoridad y confunde a Google.

En Cloudflare → DNS del dominio `ehs-solutions.online`:

1. Agrega un registro **CNAME**:
   - Nombre: `www`
   - Destino: `ehs-solutions.pages.dev` (o el hostname real de tu proyecto Pages)
   - Proxy: activado (nube naranja)
2. En Cloudflare → Rules → Redirect Rules, crea una regla:
   - Si el host es `www.ehs-solutions.online` → redirigir 301 a `https://ehs-solutions.online` conservando la ruta.

Alternativa: agregar el dominio `www` como custom domain del proyecto en Pages y dejar que Pages haga el redirect.

---

## Pendiente 2 — Google Search Console

1. Entra a https://search.google.com/search-console
2. Agrega la propiedad **Dominio**: `ehs-solutions.online`
   (verificación por DNS con el TXT que te da Google — es la más robusta)
3. Verifica
4. En **Sitemaps**, envía: `sitemap.xml`
5. En **Inspección de URL**, pega `https://ehs-solutions.online/` y pulsa **Solicitar indexación**

La primera indexación suele tardar entre 3 días y 2 semanas.

---

## Pendiente 3 — Google Business Profile (SEO local)

Para aparecer en búsquedas tipo "capacitación DC-3 cerca de mí":

1. Crea el perfil en https://business.google.com
2. Categoría: "Centro de formación" o "Servicio de formación empresarial"
3. Dirección: El Carmen, Nuevo León
4. Teléfono: +52 1 81 3082 8355
5. Sitio: https://ehs-solutions.online
6. Verifica por teléfono o correo

---

## Mejora futura recomendada

Hoy el sitio es una sola página, así que solo hay **1 URL indexable**. Para competir por
las búsquedas de cada norma (NOM-009, NOM-018, NOM-019, NOM-029, NOM-036, LOTO, CTPAT...),
lo ideal es crear **una página propia por curso**, por ejemplo:

```
/cursos/seguridad-en-trabajos-en-alturas
/cursos/espacios-confinados
/cursos/loto
```

Cada una con su título, descripción, temario, precio y `Course` JSON-LD independiente.
Eso multiplica por 14 las oportunidades de aparecer en Google.

---

## Verificación rápida

Después del deploy, comprueba:

- https://ehs-solutions.online/robots.txt
- https://ehs-solutions.online/sitemap.xml
- https://ehs-solutions.online/site.webmanifest
- https://search.google.com/test/rich-results (pega la URL del sitio)
- https://developers.facebook.com/tools/debug/ (para la vista previa de WhatsApp/Facebook)
