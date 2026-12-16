# Sitio web corporativo MAIUTEC

Sitio estático multipágina (HTML5 semántico, CSS3 con variables, JavaScript moderno sin dependencias).
Línea gráfica: **Tech Modern** (blanco, verde y formas geométricas de la marca).

## Estructura

```
/maiutec
├── index.html            Inicio
├── nosotros.html         Nosotros
├── servicios.html        Servicios
├── proyectos.html        Portafolio con filtros
├── contacto.html         Contacto con formulario validado
├── politica-de-datos.html  Política de tratamiento de datos (Ley 1581 de 2012)
├── 404.html              Página de error (Vercel la usa automáticamente)
├── sitemap.xml           Generado por build.py
├── robots.txt            Generado por build.py
├── vercel.json           Encabezados de seguridad y caché
├── /proyectos            10 páginas de detalle (mariajo, copifam, plataforma-biomedica, equipos-soluciones-lf, …)
├── /assets
│   ├── /images           og-maiutec.jpg, nosotros-dev.webp, /proyectos (capturas del brochure en WebP)
│   ├── /logos            maiutec-logo.png (original) y maiutec-logo-white.png
│   ├── /icons            favicon y apple-touch-icon
│   └── /fonts            Archivo variable (licencia OFL incluida)
├── /css/styles.css       Sistema visual global
├── /js
│   ├── main.js           Menú móvil, encabezado, año
│   ├── projects.js       Filtros del portafolio y visor de imágenes
│   └── contact.js        Validación y envío del formulario
└── /tools
    └── build.py          Generador: textos, proyectos, encabezado y footer compartidos
```

## Ejecutar localmente

La fuente se carga con `fetch` de fuentes, así que abra el sitio con un servidor local (no con doble clic):

```bash
cd maiutec
python3 -m http.server 8000
# abra http://localhost:8000
```

(Alternativa: `npx serve .` o la extensión Live Server de VS Code.)

## Editar contenido

Los HTML se generan desde `tools/build.py` (Python 3.12+ y `pip install pillow`).
Cambie textos o proyectos en las listas `PROJECTS`, `SERVICES` y `SECTORS` y ejecute:

```bash
python3 tools/build.py
```

Para añadir un proyecto: guarde sus capturas en `assets/images/proyectos/`, añada un elemento a `PROJECTS`
y su slug a `ORDER`. Se crearán la tarjeta, el filtro y la página de detalle.

## Formulario de contacto

**Modo actual: WhatsApp.** Al presionar «Enviar por WhatsApp», el formulario valida los datos y abre
WhatsApp (323 489 3758) con el mensaje completo ya escrito. Si el navegador bloquea la apertura,
la página muestra un botón para enviarlo.

**Para activar el envío por correo más adelante:**

1. Cree un formulario en un servicio como Formspree, Getform o Basin, o una función propia en Vercel.
2. En `js/contact.js`, escriba la URL en `const FORM_ENDPOINT = '...'`.
3. El botón cambia solo a «Enviar mensaje» y el sitio envía un POST JSON con
   `nombre, empresa, correo, telefono, tipo, mensaje`. WhatsApp queda como respaldo.
4. Añada el dominio del servicio a `connect-src` en la Content-Security-Policy de `vercel.json`.

## SEO incluido

- `<title>` y meta description únicos por página, `meta robots`, `canonical` y Open Graph/Twitter con URLs absolutas.
- Datos estructurados (JSON-LD): Organization y WebSite (inicio), Service (servicios), CollectionPage (proyectos),
  CreativeWork (cada proyecto), AboutPage, ContactPage y BreadcrumbList en las páginas internas.
- `sitemap.xml` con las 16 páginas indexables y su fecha; `robots.txt` apunta al sitemap.
- `404.html` lleva `noindex` y no está en el sitemap.

## Analítica y Search Console

- **Vercel Web Analytics:** ya está incluida en todas las páginas (`ANALYTICS_SRC` en `tools/build.py`).
  Solo debe estar activada en Vercel (proyecto > Analytics > Enable). Para quitarla, deje `ANALYTICS_SRC = ""`.
- **Google Search Console:** cree una propiedad de tipo «Prefijo de la URL» con `https://maiutec.vercel.app/`,
  elija el método «Etiqueta HTML», copie el valor `content` en `GOOGLE_VERIFY`, regenere, suba los cambios y pulse Verificar.
  Después envíe `sitemap.xml` en la sección Sitemaps.

## Antes de publicar (obligatorio)

1. **Dominio:** en `tools/build.py`, cambie `SITE_URL = "https://www.tudominio.com"` por su dominio real y ejecute
   `python3 tools/build.py`. Esto actualiza canonical, Open Graph, datos estructurados, sitemap y robots.
2. **Política de datos:** complete el diccionario `LEGAL` (razón social, NIT, domicilio, correo) y regenere.
   La Ley 1581 exige identificar al responsable. Se recomienda revisión de un asesor legal.
3. **Google Search Console:** agregue la propiedad de dominio, verifíquela con el registro DNS y envíe
   `https://SU-DOMINIO/sitemap.xml` en «Sitemaps». Repita en Bing Webmaster Tools (puede importar desde Search Console).
4. Si más adelante el formulario usa un servicio externo (Resend, Turnstile, etc.), añada su dominio a la
   `Content-Security-Policy` de `vercel.json` (`script-src`, `connect-src`, `frame-src`).
- Añada perfiles de redes sociales en el footer solo cuando existan los enlaces oficiales.
- El brochure no incluye correo ni dirección física; agréguelos cuando estén disponibles.
