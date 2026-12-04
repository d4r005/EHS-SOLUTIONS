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

## ✅ Completado — Arreglar `www.ehs-solutions.online`

> **Estado: RESUELTO el 2026-12-04.** `www` quedó como dominio personalizado Active con SSL,
> el CNAME apunta a `ehs-solutions.pages.dev` y la Redirect Rule `www a apex` devuelve 301
> conservando rutas y query string. Verificado en vivo.

### Detalle histórico del problema

**Datos confirmados del proyecto:**

| Dato | Valor |
|---|---|
| Nameservers | `dane.ns.cloudflare.com`, `irena.ns.cloudflare.com` |
| Proyecto Pages | `ehs-solutions.pages.dev` |
| Dominio canónico | `ehs-solutions.online` |
| Estado de `www` | Rota (error 522, el registro existe pero apunta a un origen muerto) |

### Paso 1.1 — Agregar `www` como dominio personalizado en Pages

Esto crea el registro DNS correcto automáticamente.

1. Entra a https://dash.cloudflare.com
2. Menú izquierdo → **Workers & Pages**
3. Clic en el proyecto **ehs-solutions**
4. Pestaña **Custom domains**
5. Botón **Set up a custom domain**
6. Escribe: `www.ehs-solutions.online`
7. Clic en **Continue** → **Activate domain**

Si te advierte que ya existe un registro `www`, elige reemplazarlo.

### Paso 1.2 — Verificar que el CNAME quedó bien

1. En el dashboard, entra a la zona **ehs-solutions.online**
2. Menú izquierdo → **DNS** → **Records**
3. Busca la fila `www`. Debe verse así:

| Type | Name | Content | Proxy |
|---|---|---|---|
| CNAME | www | ehs-solutions.pages.dev | Proxied (naranja) |

Si en su lugar hay un registro **A** con una IP, bórralo y créalo de nuevo:
- **Type:** `CNAME`
- **Name:** `www`
- **Target:** `ehs-solutions.pages.dev`
- **Proxy status:** Proxied (nube naranja)
- **TTL:** Auto

### Paso 1.3 — Redirigir `www` al dominio sin www (301)

1. En la zona **ehs-solutions.online** → menú izquierdo → **Rules** → **Redirect Rules**
2. Clic en **Create rule**
3. **Rule name:** `www a apex`
4. En **When incoming requests match**, elige **Custom filter expression**:
   - **Field:** `Hostname`
   - **Operator:** `equals`
   - **Value:** `www.ehs-solutions.online`
5. En **Then**:
   - **Type:** `Static`
   - **URL:** `https://ehs-solutions.online`
   - **Status code:** `301`
   - Marca **Preserve query string**
6. Clic en **Deploy**

Resultado esperado: `https://www.ehs-solutions.online` debe responder **301** hacia `https://ehs-solutions.online`.

---

## Pendiente 2 — Google Search Console

Usa la propiedad de tipo **Dominio**: cubre `www`, sin `www` y todos los subdominios en una sola.

### Paso 2.1 — Crear la propiedad

1. Entra a https://search.google.com/search-console
2. Arriba a la izquierda, abre el selector de propiedades → **+ Add property**
3. Elige la tarjeta **Domain** (NO "URL prefix")
4. Escribe: `ehs-solutions.online`
5. Clic en **Continue**

Google te mostrará un registro TXT parecido a:

```
google-site-verification=AbCdEf123456...
```

Cópialo completo.

### Paso 2.2 — Agregar el TXT en Cloudflare

1. Dashboard de Cloudflare → zona **ehs-solutions.online** → **DNS** → **Records**
2. Clic en **Add record**
3. Llena:
   - **Type:** `TXT`
   - **Name:** `@`
   - **Content:** el valor `google-site-verification=...` que te dio Google
   - **TTL:** Auto
4. Clic en **Save**

### Paso 2.3 — Verificar

1. Vuelve a la pestaña de Search Console
2. Clic en **Verify**

Suele verificar en segundos. Si falla, espera 5 minutos y reintenta (propagación DNS).

### Paso 2.4 — Enviar el sitemap

1. En Search Console, menú izquierdo → **Sitemaps**
2. En "Add a new sitemap", escribe: `sitemap.xml`
3. Clic en **Submit**

Debe quedar como `https://ehs-solutions.online/sitemap.xml` con estado **Success**.

### Paso 2.5 — Pedir la indexación de la home

1. Arriba, en la barra de búsqueda de Search Console, pega: `https://ehs-solutions.online/`
2. Espera el análisis
3. Clic en **Request indexing**

La primera indexación tarda entre 3 días y 2 semanas.

### Notas

- No agregues `ehs-solutions.pages.dev` como propiedad aparte: es un dominio duplicado y diluye la autoridad.
- Revisa **Pages** en Search Console a los 3 días para confirmar que la home quedó indexada.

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
