#!/usr/bin/env python3
"""
Genera las páginas SEO de curso y blog de EHS Solutions.
Salida: seo-pages/cursos/<slug>/index.html, seo-pages/blog/<slug>/index.html,
seo-pages/blog/index.html y seo-pages/sitemap.xml con todas las URLs.
El build copia esta carpeta a dist/.

Ejecutar desde la raíz del repo, después del build del LMS.
"""
import json, os, re, html, datetime

BASE = "https://ehs-solutions.online"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "seo-pages")
TODAY = datetime.date.today().isoformat()

NAVY, GREEN = "#002855", "#76b82a"

CSS = """
:root{--navy:#002855;--navy-deep:#001a35;--navy-light:#1a3a6b;--green:#76b82a;--green-hover:#5a8c20;--green-light:#e8f5d8;--gray-50:#f8fafc;--gray-100:#f1f5f9;--gray-300:#cbd5e1;--gray-500:#64748b;--text:#001a35;--radius:14px;--shadow:0 4px 20px rgba(0,0,0,.06);--shadow-lg:0 18px 50px rgba(0,0,0,.1)}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Segoe UI',system-ui,-apple-system,sans-serif;color:var(--text);line-height:1.65;background:#fff}
a{color:inherit}
.container{max-width:1140px;margin:0 auto;padding:0 22px}
.topbar{background:var(--navy-deep);color:#fff;padding:9px 0;font-size:.8rem}
.topbar .container{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
.topbar a{text-decoration:none;color:#fff;opacity:.9}
.topbar a:hover{opacity:1;color:var(--green)}
header.site{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--gray-100);box-shadow:0 1px 3px rgba(0,0,0,.04)}
header.site .container{display:flex;align-items:center;justify-content:space-between;height:72px;gap:18px}
header.site img{height:44px;width:auto;display:block}
nav.main{display:flex;gap:22px;align-items:center;flex-wrap:wrap}
nav.main a{text-decoration:none;font-weight:600;font-size:.9rem;color:var(--navy);white-space:nowrap}
nav.main a:hover{color:var(--green)}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--green);color:#fff;text-decoration:none;font-weight:800;padding:12px 22px;border-radius:10px;transition:.2s;border:0;cursor:pointer;font-size:.95rem}
.btn:hover{background:var(--green-hover);transform:translateY(-1px)}
.btn.ghost{background:transparent;border:2px solid rgba(255,255,255,.5);color:#fff}
.btn.ghost:hover{background:rgba(255,255,255,.12);border-color:#fff}
.hero{background:linear-gradient(135deg,var(--navy) 0%,var(--navy-deep) 100%);color:#fff;padding:54px 0 60px}
.hero .crumbs{font-size:.82rem;color:#b9c9de;margin-bottom:16px}
.hero .crumbs a{color:#b9c9de;text-decoration:none}
.hero .crumbs a:hover{color:#fff}
.badges{display:flex;gap:9px;flex-wrap:wrap;margin-bottom:16px}
.badge{background:var(--green);color:#fff;font-size:.72rem;font-weight:800;letter-spacing:.4px;text-transform:uppercase;padding:5px 12px;border-radius:999px}
.badge.alt{background:rgba(255,255,255,.16)}
.hero h1{font-size:clamp(1.85rem,4vw,2.85rem);line-height:1.16;font-weight:900;letter-spacing:-.6px;margin-bottom:16px;max-width:24ch}
.hero p.lead{font-size:1.08rem;color:#cfdcec;max-width:62ch;margin-bottom:26px}
.meta{display:flex;gap:26px;flex-wrap:wrap;font-size:.92rem;color:#cfdcec;margin-bottom:30px}
.meta span{display:flex;align-items:center;gap:7px}
.meta b{color:#fff}
.price{font-size:2rem;font-weight:900;color:#fff}
.price small{font-size:.9rem;font-weight:600;opacity:.75}
.cta-row{display:flex;gap:14px;flex-wrap:wrap;align-items:center}
section.block{padding:56px 0}
section.block.alt{background:var(--gray-50)}
h2.sec{font-size:1.65rem;font-weight:900;color:var(--navy);letter-spacing:-.4px;margin-bottom:10px}
p.sec-sub{color:var(--gray-500);margin-bottom:30px;max-width:65ch}
.grid2{display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:start}
@media(max-width:860px){.grid2{grid-template-columns:1fr}}
.temario{display:flex;flex-direction:column;gap:16px}
.mod{background:#fff;border:1px solid var(--gray-100);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow)}
.mod h3{font-size:1.05rem;color:var(--navy);font-weight:800;margin-bottom:12px;display:flex;gap:10px;align-items:baseline}
.mod h3 .num{color:var(--green);font-size:.85rem;font-weight:900}
.mod ul{list-style:none;display:flex;flex-direction:column;gap:9px}
.mod li{position:relative;padding-left:24px;color:#334155;font-size:.94rem}
.mod li:before{content:"";position:absolute;left:0;top:.52em;width:7px;height:7px;border-radius:50%;background:var(--green)}
.card{background:#fff;border:1px solid var(--gray-100);border-radius:var(--radius);padding:26px;box-shadow:var(--shadow)}
.card h3{color:var(--navy);font-size:1.05rem;margin-bottom:16px;font-weight:800}
.incluye{list-style:none;display:flex;flex-direction:column;gap:13px}
.incluye li{display:flex;gap:11px;align-items:flex-start;font-size:.94rem;color:#334155}
.incluye li svg{flex:0 0 20px;margin-top:3px;color:var(--green)}
.sticky{position:sticky;top:92px}
.faq{max-width:820px;margin:0 auto}
.faq details{background:#fff;border:1px solid var(--gray-100);border-radius:12px;padding:0;margin-bottom:12px;box-shadow:var(--shadow)}
.faq summary{cursor:pointer;padding:18px 22px;font-weight:700;color:var(--navy);list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";color:var(--green);font-size:1.4rem;font-weight:900;line-height:1}
.faq details[open] summary:after{content:"\\2212"}
.faq .ans{padding:0 22px 20px;color:#334155;font-size:.95rem}
.related{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.rel{background:#fff;border:1px solid var(--gray-100);border-radius:12px;padding:18px;text-decoration:none;box-shadow:var(--shadow);transition:.2s}
.rel:hover{transform:translateY(-2px);border-color:var(--green)}
.rel b{display:block;color:var(--navy);font-size:.95rem;margin-bottom:6px;line-height:1.3}
.rel span{color:var(--gray-500);font-size:.82rem}
.final{background:linear-gradient(135deg,var(--navy) 0%,var(--navy-deep) 100%);color:#fff;padding:56px 0;text-align:center}
.final h2{font-size:1.7rem;font-weight:900;margin-bottom:12px}
.final p{color:#cfdcec;margin-bottom:26px;max-width:60ch;margin-left:auto;margin-right:auto}
footer.site{background:var(--navy-deep);color:#a9bcd4;padding:36px 0 26px;font-size:.85rem}
footer.site .container{display:flex;justify-content:space-between;gap:18px;flex-wrap:wrap}
footer.site a{color:#cfdcec;text-decoration:none}
footer.site a:hover{color:var(--green)}
.wa{position:fixed;right:20px;bottom:20px;width:56px;height:56px;border-radius:50%;background:#25d366;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 20px rgba(37,211,102,.45);z-index:60;text-decoration:none}
.wa svg{width:30px;height:30px;fill:#fff}
.post{max-width:760px;margin:0 auto;font-size:1.03rem}
.post h2{font-size:1.45rem;color:var(--navy);font-weight:900;margin:34px 0 12px;letter-spacing:-.3px}
.post h3{font-size:1.15rem;color:var(--navy);font-weight:800;margin:26px 0 10px}
.post p{margin-bottom:16px;color:#334155}
.post ul,.post ol{margin:0 0 18px 22px;color:#334155}
.post li{margin-bottom:9px}
.post table{width:100%;border-collapse:collapse;margin:20px 0;font-size:.93rem}
.post th,.post td{border:1px solid var(--gray-300);padding:11px 13px;text-align:left;vertical-align:top}
.post th{background:var(--gray-100);color:var(--navy);font-weight:800}
.post blockquote{border-left:4px solid var(--green);background:var(--green-light);padding:16px 20px;border-radius:0 10px 10px 0;margin:22px 0;color:#334155}
.post a{color:var(--navy);font-weight:600}
.post .note{background:var(--gray-50);border:1px solid var(--gray-100);border-radius:12px;padding:18px 20px;margin:22px 0}
.blog-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}
.post-card{background:#fff;border:1px solid var(--gray-100);border-radius:var(--radius);padding:26px;box-shadow:var(--shadow);text-decoration:none;transition:.2s;display:flex;flex-direction:column}
.post-card:hover{transform:translateY(-3px);box-shadow:var(--shadow-lg);border-color:var(--green)}
.post-card .tag{font-size:.7rem;font-weight:800;text-transform:uppercase;letter-spacing:.5px;color:var(--green);margin-bottom:10px}
.post-card b{color:var(--navy);font-size:1.08rem;line-height:1.35;margin-bottom:10px;display:block}
.post-card p{color:var(--gray-500);font-size:.9rem;flex:1}
.post-card .more{margin-top:16px;color:var(--navy);font-weight:800;font-size:.85rem}
"""

def esc(s):
    return html.escape(str(s or ""), quote=True)

def nom_of(course):
    blob = " ".join([course.get("title",""), course.get("short_description",""), course.get("description","")])
    m = re.findall(r"NOM-\d+[-\w]*STPS[-\w]*", blob)
    return m[0] if m else None

def money(p):
    p = float(p or 0)
    return f"${p:,.0f}" if p.is_integer() else f"${p:,.2f}"

def wa():
    return """<a class="wa" href="https://wa.me/5218130828355" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg viewBox="0 0 24 24"><path d="M17.5 14.4c-.3-.2-1.7-.9-2-1-.3-.1-.5-.2-.7.1s-.8 1-.9 1.2c-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.5-.6c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5s-.7-1.6-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.4s1.1 2.8 1.2 3c.2.2 2.1 3.3 5.1 4.5 2.5 1 3 .8 3.6.8.5-.1 1.7-.7 1.9-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3z"/><path d="M12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.5 1.3 4.9L2 22l5.2-1.4c1.4.8 3.1 1.2 4.8 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3.1.8.8-3-.2-.3c-.9-1.4-1.4-2.9-1.4-4.5C3.8 7.5 7.5 3.8 12 3.8s8.2 3.7 8.2 8.2-3.7 8.2-8.2 8.2z"/></svg></a>"""

def shell(title, desc, canonical, og_type, body, extra_head="", keywords=""):
    kw = f'\n  <meta name="keywords" content="{esc(keywords)}">' if keywords else ""
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">{kw}
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{canonical}">
  <meta name="author" content="EHS Solutions">
  <meta name="geo.region" content="MX-NLE">
  <meta name="geo.placename" content="El Carmen, Nuevo León, México">
  <meta name="theme-color" content="#002855">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="EHS Solutions">
  <meta property="og:locale" content="es_MX">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{BASE}/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{BASE}/og-image.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <style>{CSS}</style>{extra_head}
</head>
<body>
  <div class="topbar"><div class="container">
    <div><a href="tel:+5218130828355">+52 1 81 3082 8355</a> &nbsp;·&nbsp; El Carmen, Nuevo León</div>
    <div><a href="mailto:d.robles@ehs-solutions.online">d.robles@ehs-solutions.online</a></div>
  </div></div>
  <header class="site"><div class="container">
    <a href="/"><img src="/logo.png" alt="EHS Solutions" width="129" height="44"></a>
    <nav class="main">
      <a href="/#especialidades">Especialidades</a>
      <a href="/#cursos">Cursos</a>
      <a href="/blog/">Blog</a>
      <a href="/#nosotros">Nosotros</a>
      <a href="/#contacto">Contacto</a>
      <a class="btn" href="/app/register">Inscribirme</a>
    </nav>
  </div></header>
  {body}
  <footer class="site"><div class="container">
    <div>© {datetime.date.today().year} EHS Solutions · El Carmen, N.L. México</div>
    <div><a href="/">Inicio</a> · <a href="/blog/">Blog</a> · <a href="/#contacto">Contacto</a> · <a href="/#aviso">Aviso de Privacidad</a></div>
  </div></footer>
  {wa()}
</body>
</html>"""

def write(path, content):
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------- PÁGINAS DE CURSO ----------------
def build_course(c, all_courses):
    nom = nom_of(c)
    url = f"{BASE}/cursos/{c['slug']}/"
    price = money(c["price"])
    dur = c["duration_hours"]
    nlecc = sum(len(m["lecciones"]) for m in c["temario"])
    title_seo = f"{c['title']} | Curso en Línea con DC-3 STPS"
    if len(title_seo) > 65:
        title_seo = f"{c['title']} | DC-3 STPS"
    desc_seo = (c["short_description"] or c["description"] or c["title"])[:155]

    badges = []
    if nom:
        badges.append(f'<span class="badge">{esc(nom)}</span>')
    badges.append('<span class="badge alt">Constancia DC-3 STPS</span>')
    badges.append('<span class="badge alt">100% en línea</span>')

    temario_html = ""
    for i, m in enumerate(c["temario"], 1):
        les = "".join(f"<li>{esc(l)}</li>" for l in m["lecciones"])
        temario_html += f'<div class="mod"><h3><span class="num">{i:02d}</span> {esc(m["modulo"])}</h3><ul>{les}</ul></div>'
    if not temario_html:
        temario_html = '<div class="mod"><p>Consulta el temario completo al inscribirte.</p></div>'

    faqs = [
        (f"¿Cuánto dura el curso de {c['title']}?",
         f"El programa tiene una duración estimada de {dur} horas de formación, que puedes completar a tu propio ritmo desde cualquier dispositivo."),
        ("¿Incluye constancia DC-3?",
         "Sí. Al aprobar el examen final descargas al instante tu constancia DC-3 y tu diploma, documentos que avalan tus competencias ante la STPS."),
        (f"¿Cuánto cuesta el curso?",
         f"El curso tiene un costo de {price} MXN. El pago se realiza en línea con tarjeta de crédito, tarjeta de débito o transferencia."),
        ("¿Necesito experiencia previa?",
         "No se requiere experiencia previa. El curso parte de los fundamentos y avanza hasta los procedimientos de trabajo seguro."),
        ("¿Puedo tomarlo desde el celular?",
         "Sí. La plataforma funciona en computadora, tablet y celular, y tu avance se guarda automáticamente."),
    ]
    faq_html = "".join(
        f'<details><summary>{esc(q)}</summary><div class="ans">{esc(a)}</div></details>' for q, a in faqs
    )

    related = [x for x in all_courses if x["slug"] != c["slug"]][:3]
    rel_html = "".join(
        f'<a class="rel" href="/cursos/{x["slug"]}/"><b>{esc(x["title"])}</b><span>{x["duration_hours"]} horas · {money(x["price"])} MXN</span></a>'
        for x in related
    )

    check = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>'

    body = f"""
  <section class="hero"><div class="container">
    <div class="crumbs"><a href="/">Inicio</a> › <a href="/#cursos">Cursos</a> › <span>{esc(c['title'])}</span></div>
    <div class="badges">{''.join(badges)}</div>
    <h1>{esc(c['title'])}</h1>
    <p class="lead">{esc(c['short_description'] or c['description'])}</p>
    <div class="meta">
      <span><b>{dur} horas</b> de formación</span>
      <span><b>{nlecc}</b> lecciones</span>
      <span><b>{len(c['temario'])}</b> módulos</span>
      <span><b>En línea</b>, a tu ritmo</span>
    </div>
    <div class="cta-row">
      <span class="price">{price} <small>MXN</small></span>
      <a class="btn" href="/app/courses/{c['id']}">Inscribirme ahora</a>
      <a class="btn ghost" href="https://wa.me/5218130828355?text=Hola,%20me%20interesa%20el%20curso%20{esc(c['title'])}" target="_blank" rel="noopener">Pedir informes</a>
    </div>
  </div></section>

  <section class="block"><div class="container">
    <div class="grid2">
      <div>
        <h2 class="sec">Temario del curso</h2>
        <p class="sec-sub">Contenido estructurado por módulos, diseñado para llevarte de los fundamentos a los procedimientos de trabajo seguro.</p>
        <div class="temario">{temario_html}</div>
      </div>
      <aside class="sticky">
        <div class="card">
          <h3>Qué incluye</h3>
          <ul class="incluye">
            <li>{check}<span>Constancia <b>DC-3</b> con validez ante la STPS</span></li>
            <li>{check}<span>Diploma de finalización</span></li>
            <li>{check}<span>Acceso 24/7 a videos y materiales</span></li>
            <li>{check}<span>A tu propio ritmo, sin horarios</span></li>
            <li>{check}<span>Examen en línea y descarga inmediata</span></li>
          </ul>
          <a class="btn" style="width:100%;justify-content:center;margin-top:22px" href="/app/courses/{c['id']}">Inscribirme por {price}</a>
        </div>
        <div class="card" style="margin-top:16px">
          <h3>¿Capacitas a tu equipo?</h3>
          <p style="font-size:.9rem;color:#334155;margin-bottom:14px">Planes especiales para grupos y registro masivo de trabajadores.</p>
          <a class="btn ghost" style="color:var(--navy);border-color:var(--navy);width:100%;justify-content:center" href="/#contacto">Solicitar cotización</a>
        </div>
      </aside>
    </div>
  </div></section>

  <section class="block alt"><div class="container">
    <div class="faq">
      <h2 class="sec" style="text-align:center;margin-bottom:28px">Preguntas frecuentes</h2>
      {faq_html}
    </div>
  </div></section>

  <section class="block"><div class="container">
    <h2 class="sec">Otros cursos que te pueden interesar</h2>
    <p class="sec-sub">Programas de alta especialización técnica con validez oficial.</p>
    <div class="related">{rel_html}</div>
  </div></section>

  <section class="final"><div class="container">
    <h2>Certifícate en {esc(c['title'])}</h2>
    <p>Obtén tu constancia DC-3 de validez oficial ante la STPS. Inscripción en línea, acceso inmediato y certificado al terminar.</p>
    <a class="btn" href="/app/courses/{c['id']}">Inscribirme por {price} MXN</a>
  </div></section>"""

    ld_course = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": c["title"],
        "description": c["short_description"] or c["description"] or c["title"],
        "url": url,
        "provider": {"@type": "EducationalOrganization", "name": "EHS Solutions", "url": BASE + "/", "sameAs": BASE + "/"},
        "inLanguage": "es-MX",
        "educationalLevel": c.get("difficulty_level") or "beginner",
        "teaches": [l for m in c["temario"] for l in m["lecciones"]][:12],
        "hasCourseInstance": {
            "@type": "CourseInstance",
            "courseMode": "online",
            "courseWorkload": f"PT{dur}H"
        },
        "offers": {
            "@type": "Offer",
            "price": str(int(c["price"])) if float(c["price"]).is_integer() else str(c["price"]),
            "priceCurrency": "MXN",
            "availability": "https://schema.org/InStock",
            "url": url,
            "category": "Paid"
        }
    }
    ld_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
    }
    ld_crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Cursos", "item": BASE + "/#cursos"},
            {"@type": "ListItem", "position": 3, "name": c["title"], "item": url},
        ]
    }
    extra = "".join(
        f'\n  <script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>'
        for b in (ld_course, ld_faq, ld_crumb)
    )
    keywords = f"{c['title'].lower()}, curso {c['title'].lower()} en línea, DC-3, STPS, capacitación EHS"
    if nom:
        keywords = f"curso {nom.lower()}, " + keywords

    return shell(title_seo, desc_seo, url, "website", body, extra, keywords)

# ---------------- BLOG ----------------
def build_article(a, all_articles):
    url = f"{BASE}/blog/{a['slug']}/"
    related = [x for x in all_articles if x["slug"] != a["slug"]][:3]
    rel_html = "".join(
        f'<a class="rel" href="/blog/{x["slug"]}/"><b>{esc(x["title"])}</b><span>{esc(x["tag"])}</span></a>'
        for x in related
    )
    ld_art = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": a["title"],
        "description": a["description"],
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "datePublished": a["date"],
        "dateModified": a["date"],
        "inLanguage": "es-MX",
        "author": {"@type": "Organization", "name": "EHS Solutions", "url": BASE + "/"},
        "publisher": {
            "@type": "Organization", "name": "EHS Solutions",
            "logo": {"@type": "ImageObject", "url": BASE + "/logo.png"}
        }
    }
    ld_crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": a["title"], "item": url},
        ]
    }
    extra = "".join(
        f'\n  <script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>'
        for b in (ld_art, ld_crumb)
    )
    body = f"""
  <section class="hero" style="padding:44px 0 48px"><div class="container">
    <div class="crumbs"><a href="/">Inicio</a> › <a href="/blog/">Blog</a> › <span>{esc(a['tag'])}</span></div>
    <h1 style="max-width:30ch">{esc(a['title'])}</h1>
    <p class="lead" style="margin-bottom:0">{esc(a['description'])}</p>
  </div></section>
  <section class="block"><div class="container">
    <article class="post">{a['html']}</article>
    <div style="max-width:760px;margin:44px auto 0;padding-top:30px;border-top:1px solid var(--gray-100)">
      <h2 class="sec" style="font-size:1.25rem">Sigue leyendo</h2>
      <div class="related" style="margin-top:18px">{rel_html}</div>
    </div>
  </div></section>
  <section class="final"><div class="container">
    <h2>Capacítate con validez oficial</h2>
    <p>Cursos 100% en línea con constancia DC-3 ante la STPS. Acceso inmediato y certificado al terminar.</p>
    <a class="btn" href="/#cursos">Ver catálogo de cursos</a>
  </div></section>"""
    return shell(a["title"] + " | EHS Solutions", a["description"], url, "article", body, extra, a.get("keywords", ""))

def build_blog_index(articles):
    cards = "".join(
        f'''<a class="post-card" href="/blog/{a['slug']}/">
      <div class="tag">{esc(a['tag'])}</div>
      <b>{esc(a['title'])}</b>
      <p>{esc(a['description'])}</p>
      <div class="more">Leer artículo →</div>
    </a>''' for a in articles
    )
    body = f"""
  <section class="hero" style="padding:44px 0 48px"><div class="container">
    <div class="crumbs"><a href="/">Inicio</a> › <span>Blog</span></div>
    <h1>Blog de seguridad y salud en el trabajo</h1>
    <p class="lead" style="margin-bottom:0">Guías prácticas sobre constancias DC-3, normas STPS y capacitación EHS para empresas y trabajadores en México.</p>
  </div></section>
  <section class="block"><div class="container">
    <div class="blog-grid">{cards}</div>
  </div></section>"""
    ld = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "Blog de EHS Solutions",
        "description": "Guías sobre constancias DC-3, normas STPS y capacitación EHS en México.",
        "url": f"{BASE}/blog/",
        "inLanguage": "es-MX",
        "publisher": {"@type": "Organization", "name": "EHS Solutions", "url": BASE + "/"},
        "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f"{BASE}/blog/{a['slug']}/",
                      "datePublished": a["date"], "description": a["description"]} for a in articles],
    }
    extra = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return shell("Blog de Seguridad y Salud en el Trabajo | EHS Solutions",
                 "Guías sobre constancias DC-3, normas STPS y capacitación EHS en México.",
                 f"{BASE}/blog/", "website", body, extra)

def build_sitemap(courses, articles):
    urls = [(f"{BASE}/", "1.0", "weekly")]
    urls.append((f"{BASE}/blog/", "0.7", "weekly"))
    for c in courses:
        urls.append((f"{BASE}/cursos/{c['slug']}/", "0.9", "monthly"))
    for a in articles:
        urls.append((f"{BASE}/blog/{a['slug']}/", "0.7", "monthly"))
    items = "".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
        f"    <changefreq>{cf}</changefreq>\n    <priority>{p}</priority>\n  </url>\n"
        for u, p, cf in urls
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + items + '</urlset>\n')

def main():
    courses = json.load(open(os.path.join(ROOT, "content/courses.json"), encoding="utf-8"))
    articles = json.load(open(os.path.join(ROOT, "content/articles.json"), encoding="utf-8"))
    articles.sort(key=lambda a: a["date"], reverse=True)

    for c in courses:
        write(f"cursos/{c['slug']}/index.html", build_course(c, courses))
    for a in articles:
        write(f"blog/{a['slug']}/index.html", build_article(a, articles))
    write("blog/index.html", build_blog_index(articles))
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(build_sitemap(courses, articles))

    print(f"  cursos: {len(courses)} | artículos: {len(articles)} | sitemap: {2+len(courses)+len(articles)} URLs")

if __name__ == "__main__":
    main()
