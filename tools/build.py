#!/usr/bin/env python3
"""
MAIUTEC — generador del sitio estático.

Todas las páginas comparten encabezado, pie, metadatos SEO y datos de proyectos
definidos aquí. Para cambiar un texto o añadir un proyecto, edite este archivo y ejecute:

    python3 tools/build.py

Requiere Python 3.8+ y Pillow (pip install pillow) para leer el tamaño de las imágenes.
El resultado son archivos HTML estáticos listos para publicar en cualquier hosting.
"""
from pathlib import Path
from html import escape
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SITE = "MAIUTEC"
PHONE = "323 489 3758"
WA = "https://wa.me/573234893758"
WA_MSG = WA + "?text=" + "Hola%20MAIUTEC%2C%20quiero%20hablar%20de%20un%20proyecto."
# ⚠️ CAMBIAR antes de publicar: dominio definitivo, sin "/" al final. Se usa en canonical, Open Graph,
# datos estructurados, sitemap.xml y robots.txt. Después ejecute: python3 tools/build.py
SITE_URL = "https://maiutec.vercel.app"

# Vercel Web Analytics (sin cookies). Ruta del script que muestra Vercel en Analytics > Get Started > «HTML».
# Déjelo vacío ("") para desactivar la analítica.
ANALYTICS_SRC = "/_vercel/insights/script.js"

# Google Search Console: valor "content" de la etiqueta <meta name="google-site-verification" ...>.
# Déjelo vacío hasta tenerlo.
GOOGLE_VERIFY = "0xC0QBSswMQNDGUVEc7BMUh75LK4ZPbI90MkRXAqmug"

# ------------------------------------------------------------------ iconos
I = {
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2.5 3.5h2.6l2.3 11.2a1.5 1.5 0 0 0 1.5 1.2h8.8a1.5 1.5 0 0 0 1.5-1.1l1.6-6.8H6.2"/>',
 "build": '<path d="M3 21h18M5 21V10l7-5 7 5v11"/><path d="M9.5 21v-5h5v5M9 12h.01M15 12h.01"/>',
 "fintech": '<path d="M3 20h18"/><path d="M6 16v-5M11 16V7M16 16v-3M21 4l-5 5-4-3-5 5"/>',
 "edu": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5M22 9v6"/>',
 "box": '<path d="M21 8l-9-5-9 5 9 5z"/><path d="M3 8v8l9 5 9-5V8M12 13v8"/>',
 "crm": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18.5 14.8c1.6.8 2.6 2.5 3 5.2"/>',
 "ux": '<path d="M12 3a9 9 0 1 0 0 18c1.4 0 2-1 2-2 0-1.4-1-1.6-1-3 0-1 .8-2 2-2h2a4 4 0 0 0 4-4c0-4-4-7-9-7z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10" cy="7" r="1.2"/><circle cx="15" cy="7" r="1.2"/>',
 "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
 "list": '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1.2"/><circle cx="4.5" cy="12" r="1.2"/><circle cx="4.5" cy="18" r="1.2"/>',
 "sprint": '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v4h-4"/>',
 "gift": '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 13h18"/>',
 "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2"/><path d="M9 15l-3-3c1.5-5 6-9 14-9 0 8-4 12.5-9 14z"/><circle cx="14.5" cy="9.5" r="1.6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "heart": '<path d="M12 20s-7.5-4.4-7.5-10A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 7.5 3c0 5.6-7.5 10-7.5 10z"/>',
 "hands": '<path d="M7 11l3-3a2 2 0 0 1 2.8 0l4.2 4.2a2 2 0 0 1 0 2.8L14 18"/><path d="M3 13l4 4M21 9l-4-4M10 15l2 2M12 13l2 2"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3"/>',
 "users": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-3.8 3.7-5.5 7-5.5s6 1.7 7 5.5"/>',
 "phone": '<path d="M5 3.5h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.6 6.6l1.4-2.3 4.5 1.8V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5.5a2 2 0 0 1 2-2z"/>',
 "chat": '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/><path d="M9.2 8.6c.2-.5.5-.5.8-.5h.5c.2 0 .4 0 .5.4l.6 1.5c.1.3 0 .5-.1.6l-.5.6c-.1.1-.2.3 0 .5.6 1 1.4 1.8 2.4 2.3.2.1.4.1.5 0l.6-.7c.2-.2.4-.2.6-.1l1.4.7c.3.1.4.3.4.5 0 .9-.6 1.8-1.7 1.9-1.3.1-3.3-.6-5-2.3-1.7-1.6-2.4-3.5-2.3-4.6z"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 "lock": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "card": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6.5 15h4"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.4"/>',
 "doc": '<path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M8.5 13h7M8.5 17h5"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.7 5.6 3.7 9s-1.2 6.4-3.7 9c-2.5-2.6-3.7-5.6-3.7-9S9.5 5.6 12 3z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "photo": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
 "steth": '<path d="M6 3v6a4 4 0 0 0 8 0V3M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
 "cube": '<path d="M12 2.5l8.5 4.8v9.4L12 21.5l-8.5-4.8V7.3z"/><path d="M3.5 7.3L12 12l8.5-4.7M12 12v9.5"/>',
 "settings": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
}
def ico(name, w=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'

# ------------------------------------------------------------------ imágenes
def img(src, alt, p="", cls="", lazy=True, sizes=None):
    """src relativo a la raíz del sitio; p = prefijo ('' o '../')."""
    w, h = Image.open(ROOT / src).size
    attrs = f'src="{p}{src}" alt="{escape(alt)}" width="{w}" height="{h}"'
    if cls: attrs += f' class="{cls}"'
    attrs += ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"'
    return f"<img {attrs}>"

P = "assets/images/proyectos/"

# ------------------------------------------------------------------ proyectos (solo lo documentado en el brochure)
PROJECTS = [
 dict(slug="mariajo", name="Mariajo Summer Camp", title="Inscripción de estudiantes", kind="Dashboard de inscripciones",
      cats=["educacion", "plataformas"], label="Educación",
      logo="mariajo-logo", imgs=[("mariajo-1", "Sitio de Mariajo Summer Camp en escritorio y móvil con el proceso «Inscríbete en solo 3 pasos»")],
      desc="Página web con un dashboard que guarda las inscripciones de estudiantes para sus vacaciones, integrada con la pasarela de pagos PayU.",
      need="Recibir y organizar en un solo lugar las inscripciones de los estudiantes para el programa de vacaciones, con el pago en línea como parte del mismo proceso.",
      sol="Un sitio con un proceso de inscripción guiado, conectado a un dashboard donde quedan guardadas las inscripciones y a PayU para el pago.",
      feats=[("list", "Dashboard que guarda las inscripciones"), ("card", "Integración con la pasarela de pagos PayU"), ("check", "Inscripción guiada en 3 pasos"), ("users", "Registro de estudiantes para vacaciones")],
      collab="Codicii E.A SAS"),
 dict(slug="copifam", name="Droguerías Copifam", title="E-commerce", kind="Plataforma de comercio electrónico",
      cats=["ecommerce", "plataformas"], label="E-commerce",
      logo="copifam-logo", imgs=[("copifam-1", "Tienda en línea de Droguerías Copifam en escritorio y móvil")],
      desc="Plataforma tipo e-commerce con un dashboard para publicar productos, gestionar categorías, atributos, códigos de descuento e inventario, y consultar reportes estadísticos de compras.",
      need="Vender en línea y administrar el catálogo, las promociones y el inventario desde un mismo panel, con datos para entender las compras.",
      sol="Una tienda en línea con dashboard administrativo que reúne la publicación de productos, la gestión comercial y los reportes estadísticos de compras.",
      feats=[("box", "Publicación de productos"), ("layers", "Categorías y atributos"), ("tag", "Códigos de descuento"), ("cube", "Gestión de inventario"), ("chart", "Reportes estadísticos de compras"), ("settings", "Dashboard de administración")],
      collab="Codicii E.A SAS"),
 dict(slug="plataforma-biomedica", name="Plataforma de gestión biomédica", title="Gestión de equipos médicos", kind="Plataforma a la medida",
      cats=["salud", "plataformas"], label="Salud",
      logo="lf-logo", client="Equipos y Soluciones LF S.A.S.",
      imgs=[("lf-portal-1", "Pantalla de inicio de sesión de la plataforma de gestión biomédica de Equipos y Soluciones LF")],
      desc="Plataforma web a la medida para Equipos y Soluciones LF S.A.S. que digitaliza la gestión de mantenimientos y calibraciones de equipos médicos, centraliza la información de clientes y equipos y mejora la trazabilidad de cada servicio.",
      need="La empresa necesitaba digitalizar y automatizar sus procesos operativos, centralizar la información y fortalecer la trazabilidad de los equipos que atiende, mejorando a la vez la experiencia de sus clientes.",
      sol="Una plataforma privada donde el equipo de LF administra clientes, equipos y servicios, y sus clientes consultan la información de sus equipos con acceso seguro. Las solicitudes que llegan desde el sitio web se gestionan aquí, con notificaciones automáticas por correo. Al tratarse de una plataforma privada, solo mostramos su pantalla de acceso.",
      feats=[("steth", "Gestión de clientes y equipos médicos"), ("doc", "Reportes de mantenimiento y calibración"), ("users", "Acceso para los clientes de la empresa"), ("lock", "Acceso seguro y notificaciones por correo")],
      collab=None),
 dict(slug="equipos-soluciones-lf", name="Equipos y Soluciones LF", title="Sitio web corporativo", kind="Sitio web con solicitud de servicios",
      cats=["corporativo", "salud"], label="Sitio corporativo",
      logo="lf-logo", client="Equipos y Soluciones LF S.A.S.",
      imgs=[("lf-web-1", "Página de inicio del sitio web de Equipos y Soluciones LF: soluciones integrales para los sectores salud e industrial"), ("lf-web-2", "Sección de servicios: mantenimiento, calibración, venta de equipos médicos y consultoría")],
      desc="Sitio web corporativo de Equipos y Soluciones LF S.A.S., empresa de mantenimiento, calibración, consultoría y suministro de equipos para los sectores salud e industrial, con un chat bot de WhatsApp como asistente.",
      need="Presentar con claridad los servicios de ingeniería de la empresa y facilitar que hospitales, clínicas e industrias soliciten un servicio en línea.",
      sol="Un sitio corporativo con secciones de servicios, sectores, proceso de trabajo y blog, y un formulario de solicitud de servicio conectado a la plataforma de gestión biomédica que desarrollamos para la misma empresa.",
      feats=[("globe", "Presentación de servicios y sectores"), ("list", "Solicitud de servicios en línea"), ("layers", "Conexión con la plataforma de gestión"), ("chat", "Chat bot de WhatsApp como asistente"), ("doc", "Blog")],
      collab=None),
 dict(slug="federacion-medica", name="Federación Médica Colombiana", title="Plataforma digital", kind="Certificación, CMS y tienda virtual",
      cats=["educacion", "ecommerce", "salud"], label="Educación",
      logo="federacion-logo",
      imgs=[("federacion-1", "Página de inicio de la Plataforma Digital de la Federación Médica Colombiana"), ("federacion-2", "Sección de convenios y destacados del mes en escritorio y móvil"), ("federacion-3", "Tienda virtual con cursos y categorías")],
      desc="Plataforma desarrollada en dos partes: un sistema de certificación para estudiantes de medicina y un sitio tipo CMS con tienda virtual integrada a las plataformas de pago de cada convenio.",
      need="Los estudiantes de medicina hacen cursos no continuos con distintas empresas, y la Federación necesitaba certificarlos y llevar el registro de los cursos vendidos en cada convenio.",
      sol="Parte 1: una plataforma de certificación donde, si el estudiante vio 2 o 3 cursos con distintas empresas, puede descargar el certificado; el sistema verifica que aprobó el curso, sea gratuito o de pago. Parte 2: un sitio tipo CMS donde se actualizan todas las secciones a la medida, y una tienda virtual que registra los cursos vendidos de los diferentes convenios, integrando las plataformas de pago de cada uno.",
      feats=[("edu", "Certificación para estudiantes de medicina"), ("doc", "Descarga de certificados con verificación de aprobación"), ("layers", "Cursos con distintas empresas, gratuitos o de pago"), ("settings", "CMS para actualizar todo el sitio"), ("cart", "Tienda virtual"), ("card", "Integración de pasarelas de pago por convenio"), ("chart", "Registro de cursos vendidos por convenio")],
      collab="ADAS Agencia Digital"),
 dict(slug="la-nota-empresarial", name="La Nota Empresarial", title="Plataforma integral", kind="Información financiera y comercial",
      cats=["plataformas"], label="Información empresarial",
      logo="lanota-logo",
      imgs=[("lanota-1", "Página principal de La Nota Empresarial: la información financiera del mercado colombiano"), ("lanota-2", "Vistas móviles de La Nota Empresarial con planes y precios"), ("lanota-3", "Vista de créditos de La Nota Empresarial")],
      desc="Desarrollo de una plataforma integral que centraliza la información financiera y comercial de las empresas más importantes de Colombia.",
      need="Reunir en una sola plataforma la información financiera y comercial de las empresas más importantes de Colombia.",
      sol="Una plataforma integral, con versión para escritorio y móvil, desarrollada en conjunto con Monos Expertos, a quienes MAIUTEC apoyó con el desarrollo.",
      feats=[("fintech", "Información financiera centralizada"), ("chart", "Información comercial de empresas"), ("globe", "Empresas más importantes de Colombia"), ("card", "Sección de planes y precios")],
      collab="Monos Expertos"),
 dict(slug="romance-relax", name="Colchones Romance Relax", title="Experiencia de compra de colchón", kind="Flujo de compra con avatares 3D",
      cats=["ecommerce"], label="E-commerce",
      logo="romance-logo",
      imgs=[("romance-1", "Pantalla de bienvenida de la Experiencia Avatar de Colchones Romance Relax"), ("romance-2", "Experiencia Avatar en móvil"), ("romance-3", "Construcción del avatar 3D del usuario"), ("romance-4", "Avatar 3D recostado sobre el colchón"), ("romance-5", "Vista del avatar para mostrar el soporte del colchón")],
      desc="Página web que lleva al usuario a vivir la experiencia personalizada de compra de la marca Romance Relax a través de un medio digital.",
      need="Llevar al canal digital la experiencia personalizada de compra de un colchón y convertir a los visitantes en clientes.",
      sol="El desarrollo giró en torno a lo visual: personajes 3D que funcionan como avatar para que el usuario tenga una idea más clara de las ventajas de comprar con la marca. El flujo tiene pasos simples y termina creando un lead con los datos necesarios para que un asesor pueda convertir al usuario en cliente.",
      feats=[("heart", "Experiencia de compra personalizada"), ("users", "Personajes 3D como avatar"), ("list", "Flujo de pasos simples"), ("target", "Generación de leads para asesores comerciales")],
      collab="Catapulta Producciones"),
 dict(slug="grupo-consultor-seguros", name="Grupo Consultor de Seguros", title="Desarrollo y diseño", kind="Sitio web corporativo",
      cats=["corporativo"], label="Sitio corporativo",
      logo="gcs-logo",
      imgs=[("gcs-1", "Página principal del Grupo Consultor de Seguros GCS"), ("gcs-2", "Sección de aliados y pagos del sitio GCS"), ("gcs-3", "Vista móvil con las líneas de seguros: bienes y patrimonio")],
      desc="Sitio web creado para que la marca transmitiera de forma más clara y precisa sus servicios y lograra un mayor alcance.",
      need="La marca necesitaba transmitir de una manera más clara y precisa sus servicios para obtener un mayor alcance.",
      sol="Un sitio que presenta los servicios destacados del grupo de forma ordenada, con versión móvil y secciones informativas por tipo de seguro.",
      feats=[("shield", "Análisis integral del riesgo"), ("layers", "Estructuración del programa de seguros"), ("edu", "Capacitaciones sobre los ramos contratados"), ("hands", "Asesoría técnica y jurídica en reclamaciones")],
      collab="Codicii E.A SAS"),
 dict(slug="loint", name="LOINT", title="Componentes intuitivos", kind="Sitio web informativo",
      cats=["corporativo"], label="Sitio corporativo",
      logo="loint-logo",
      imgs=[("loint-1", "Sitio de LOINT: línea institucional, categorías de producto y galería de fotos")],
      desc="Sitio web informativo que presenta servicios de diseño, confección y comercialización de dotación textil para todos los sectores de la economía, a nivel nacional e internacional.",
      need="Presentar con claridad la oferta de diseño, confección y comercialización de dotación textil para todos los sectores de la economía.",
      sol="Un sitio informativo con componentes intuitivos: líneas de producto, categorías visuales y galería de fotos.",
      feats=[("globe", "Sitio web informativo"), ("ux", "Servicios de diseño y confección"), ("box", "Comercialización de dotación textil"), ("photo", "Galería de fotos"), ("rocket", "Cobertura nacional e internacional")],
      collab="Codicii E.A SAS"),
 dict(slug="ubacura", name="UBACURA", title="Proyecto de investigación", kind="Plataforma para la comunidad médica",
      cats=["salud", "plataformas"], label="Salud",
      logo="ubacura-logo",
      imgs=[("ubacura-1", "Inicio de sesión del proyecto UBACURA"), ("ubacura-2", "Formulario de registro de UBACURA"), ("ubacura-3", "Creación de paciente con información general"), ("ubacura-4", "Panel de bienvenida con documentos y tutorial"), ("ubacura-5", "Registro de la información del tratamiento")],
      desc="Plataforma que le permite a la comunidad médica digitalizar, automatizar y acelerar la inscripción de pacientes y el monitoreo de tratamientos o síntomas.",
      need="La inscripción de pacientes y el monitoreo de tratamientos o síntomas era un proceso complejo y demorado.",
      sol="Una plataforma que digitaliza y automatiza esos procesos para volverlos intuitivos, efectivos y de fácil acceso.",
      feats=[("doc", "Digitalización de procesos"), ("users", "Inscripción automatizada de pacientes"), ("chart", "Monitoreo de tratamientos y síntomas"), ("ux", "Acceso intuitivo a la información")],
      collab="ADAS Agencia Digital"),
]
BY = {p["slug"]: p for p in PROJECTS}
FILTERS = [("todos", "Todos"), ("ecommerce", "E-commerce"), ("educacion", "Educación"), ("salud", "Salud"), ("plataformas", "Plataformas y dashboards"), ("corporativo", "Sitios corporativos")]

SECTORS = [
 ("cart", "E-commerce", "Tiendas en línea con catálogo, inventario, descuentos y pagos."),
 ("build", "Construcción", "Plataformas a la medida para la operación de proyectos."),
 ("fintech", "Fintech", "Soluciones digitales para información y servicios financieros."),
 ("edu", "Educación", "Inscripciones, cursos y certificación en línea."),
 ("box", "Productos e inventarios", "Gestión de catálogos, existencias y movimientos."),
 ("crm", "CRM personalizados", "Relación con clientes adaptada a tu proceso comercial."),
]

SERVICES = [
 dict(id="ui-ux", icon="ux", name="Diseño UI/UX personalizado", short="Experiencias únicas que se alinean con la marca y los objetivos del cliente.",
      items=["Experiencias digitales únicas", "Diseño centrado en el usuario", "Interfaces alineadas con la identidad de marca", "Experiencias intuitivas y funcionales"]),
 dict(id="software", icon="code", name="Desarrollo de software a la medida", short="Construcción de aplicaciones móviles, sistemas web y soluciones empresariales.",
      items=["Aplicaciones móviles", "Sistemas web", "Soluciones empresariales", "Plataformas personalizadas"]),
 dict(id="consultoria", icon="compass", name="Consultoría tecnológica", short="Ayuda a definir los requerimientos y la arquitectura del software según las necesidades del negocio.",
      items=["Definición de requerimientos", "Arquitectura de software", "Análisis de necesidades del negocio", "Orientación tecnológica"]),
]

# ------------------------------------------------------------------ plantilla
FONTS = '<link rel="preload" href="{p}assets/fonts/archivo-variable.woff2" as="font" type="font/woff2" crossorigin>'
NAV = [("index.html", "Inicio"), ("nosotros.html", "Nosotros"), ("servicios.html", "Servicios"), ("proyectos.html", "Proyectos"), ("contacto.html", "Contacto")]

def absu(path):
    """URL absoluta pública de una ruta del sitio ('index.html' → raíz)."""
    path = "" if path == "index.html" else path
    return f"{SITE_URL}/{path}"

def jsonld(obj):
    import json
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"

def crumbs_ld(items):
    """items: [(nombre, ruta)] desde Inicio."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": absu(r)} for i, (n, r) in enumerate(items)]}

ORG = {"@type": "Organization", "@id": f"{SITE_URL}/#organization", "name": "MAIUTEC", "url": f"{SITE_URL}/",
       "logo": f"{SITE_URL}/assets/logos/maiutec-logo.png",
       "description": "Empresa tecnológica enfocada en crear soluciones de software eficientes y visualmente impactantes.",
       "telephone": "+57 323 489 3758",
       "contactPoint": {"@type": "ContactPoint", "telephone": "+57 323 489 3758", "contactType": "sales", "availableLanguage": "Spanish"}}

def add_ld(html, *objs):
    return html.replace("</head>", "".join(jsonld(o) for o in objs) + "\n</head>", 1)

def head(title, desc, p="", path="index.html", extra="", search="", noindex=False, ld=None):
    og_img = f"{SITE_URL}/assets/images/og-maiutec.jpg"
    url = absu(path)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    canon = "" if noindex else f'<link rel="canonical" href="{url}">\n'
    lds = "".join(jsonld(x) for x in (ld or []))
    return f'''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="claude:search" content="{escape(search or desc)}">
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="{robots}">
{canon}<meta name="theme-color" content="#35E878">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MAIUTEC">
<meta property="og:locale" content="es_CO">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logotipo de MAIUTEC sobre fondo verde">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" type="image/png" href="{p}assets/icons/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/icons/apple-touch-icon.png">
{FONTS.format(p=p)}
<link rel="stylesheet" href="{p}css/styles.css">
{lds}{extra}{f'<meta name="google-site-verification" content="{GOOGLE_VERIFY}">' if GOOGLE_VERIFY else ""}
{f'<script defer src="{ANALYTICS_SRC}"></script>' if ANALYTICS_SRC else ""}
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
'''

def header(active, p=""):
    links = "".join(f'<a href="{p}{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="hdr">
 <div class="wrap">
  <a class="logo" href="{p}index.html" aria-label="MAIUTEC, ir al inicio">
   <img class="on-light" src="{p}assets/logos/maiutec-logo.png" alt="MAIUTEC" width="796" height="106">
   <img class="on-dark" src="{p}assets/logos/maiutec-logo-white.png" alt="MAIUTEC" width="796" height="106">
  </a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menú"><span></span></button>
  <nav class="nav" id="nav" aria-label="Principal">{links}<a class="btn" href="{p}contacto.html">Hablemos de tu proyecto</a></nav>
  <a class="btn sm hdr-cta" href="{p}contacto.html">Hablemos de tu proyecto {ico("arrow")}</a>
 </div>
</header>
'''

def footer(p="", scripts=("main.js",)):
    nav = "".join(f'<li><a href="{p}{h}">{t}</a></li>' for h, t in NAV)
    svcs = "".join(f'<li><a href="{p}servicios.html#{s["id"]}">{s["name"]}</a></li>' for s in SERVICES)
    js = "".join(f'<script src="{p}js/{s}" defer></script>' for s in scripts)
    return f'''<footer class="ftr">
 <div class="geo ring" aria-hidden="true"></div>
 <div class="wrap rel">
  <div class="grid">
   <div class="brand">
    <img src="{p}assets/logos/maiutec-logo-white.png" alt="MAIUTEC" width="796" height="106" loading="lazy">
    <p>Diseño, desarrollo e innovación: soluciones de software eficientes y visualmente impactantes, hechas a la medida de cada cliente.</p>
   </div>
   <div><h4>Navegación</h4><ul>{nav}</ul></div>
   <div><h4>Servicios</h4><ul>{svcs}</ul></div>
   <div><h4>Contacto</h4><ul>
    <li><a href="tel:+573234893758">{PHONE}</a></li>
    <li><a class="wa-line" href="{WA_MSG}" target="_blank" rel="noopener">{ico("chat", 1.8)} WhatsApp</a></li>
    <li><a href="{p}contacto.html">Escríbenos</a></li>
   </ul></div>
  </div>
  <div class="bottom"><span>© <span data-year>2026</span> MAIUTEC. Todos los derechos reservados.</span><a href="{p}politica-de-datos.html">Política de tratamiento de datos</a></div>
 </div>
</footer>
<a class="wa-float" href="{WA_MSG}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{ico("chat", 1.8)}</a>
{js}
</body>
</html>
'''

def cta(p="", title="¿Tienes un proyecto en mente?", text="Queremos ayudarte a alcanzar tus objetivos. Contáctanos y empecemos a trabajar juntos."):
    return f'''<section class="band" aria-labelledby="cta-t">
 <div class="wrap">
  <div class="cta">
   <div class="geo ring" aria-hidden="true"></div><div class="geo disc" aria-hidden="true"></div><div class="geo dots" aria-hidden="true"></div>
   <div><h2 id="cta-t">{title}</h2><p>{text}</p></div>
   <div class="acts">
    <a class="btn wa" href="{WA_MSG}" target="_blank" rel="noopener">{ico("chat", 1.8)} Escríbenos por WhatsApp</a>
    <a class="btn ghost" href="{p}contacto.html">Ir al formulario {ico("arrow")}</a>
   </div>
  </div>
 </div>
</section>
'''

def pcard(pr, p="", cls=""):
    main = pr["imgs"][0]
    pills = f'<span class="pill">{pr["label"]}</span><span class="pill">{pr["kind"]}</span>'
    return f'''<a class="pcard {cls}" href="{p}proyectos/{pr["slug"]}.html" data-cat="{" ".join(pr["cats"])}">
 <span class="go" aria-hidden="true">{ico("arrow")}</span>
 <div class="media">{img(P + main[0] + ".webp", main[1], p)}</div>
 <div class="body"><div class="meta">{pills}</div><h3>{pr["name"]}</h3><p>{pr["title"]}</p></div>
</a>'''

def steps(items):
    return '<ol class="steps" role="list">' + "".join(
        f'<li class="step"><span class="dot">{ico(i)}</span><h3>{t}</h3><p>{d}</p></li>' for i, t, d in items) + "</ol>"

WORK_STEPS = [
 ("users", "Entendemos tu negocio", "Conversamos sobre tu operación y definimos juntos los requerimientos."),
 ("ux", "Diseñas con nosotros", "Ves y apruebas las pantallas antes de empezar a programar."),
 ("code", "Lo ves crecer", "Recibes avances funcionales que puedes probar durante el proyecto."),
 ("rocket", "Lanzamos contigo", "Ponemos tu plataforma en marcha y te acompañamos en el arranque."),
 ("hands", "Seguimos a tu lado", "Soporte post-lanzamiento y mejoras cuando tu negocio las necesite."),
]

def write(path, html):
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("✓", path)

# ================================================================== INICIO
def page_index():
    p = ""
    sectors = "".join(f'<article class="sector"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></article>' for i, t, d in SECTORS)
    svcs = ""
    for n, s in enumerate(SERVICES):
        lis = "".join(f"<li>{x}</li>" for x in s["items"][:3])
        svcs += f'''<article class="svc{" feature" if n == 1 else ""}">
 <div class="num"><span>0{n+1}</span><span class="ico">{ico(s["icon"])}</span></div>
 <h3>{s["name"]}</h3><p>{s["short"]}</p><ul>{lis}</ul>
 <a class="link" href="servicios.html#{s["id"]}">Ver el servicio {ico("arrow")}</a>
</article>'''
    feat = pcard(BY["federacion-medica"], p, "wide") + pcard(BY["copifam"], p, "dark") + pcard(BY["romance-relax"], p) + pcard(BY["ubacura"], p, "wide")
    ld = [{"@context": "https://schema.org", "@graph": [ORG,
            {"@type": "WebSite", "@id": f"{SITE_URL}/#website", "url": f"{SITE_URL}/", "name": "MAIUTEC", "inLanguage": "es-CO", "publisher": {"@id": f"{SITE_URL}/#organization"}}]}]
    html = head("MAIUTEC | Desarrollo de software a la medida en Colombia",
                "Desarrollo de software a la medida, diseño UI/UX y consultoría tecnológica. Plataformas web, apps móviles, e-commerce y CRM eficientes y visualmente impactantes.",
                p, "index.html", "",
                "Sitio corporativo de MAIUTEC, empresa de desarrollo de software. Página de inicio con hero verde y mockups de proyectos reales, sectores, servicios, portafolio, forma de trabajo con el cliente y contacto por WhatsApp. Estilo agencia tecnológica moderna, blanco y verde.", ld=ld)
    html += header("index.html", p)
    html += f'''<main id="main">
<section class="hero" aria-labelledby="h1">
 <div class="wrap">
  <div class="hero-in rel">
   <span class="tag">Diseño · Desarrollo · Innovación</span>
   <h1 id="h1">Software a la medida que <span class="mark">impulsa</span> tu negocio</h1>
   <p class="lead">Creamos plataformas, sistemas web y aplicaciones eficientes y visualmente impactantes. Combinamos procesos ágiles y automatizados con un diseño centrado en el usuario.</p>
   <div class="ctas">
    <a class="btn" href="servicios.html">Conoce nuestros servicios {ico("arrow")}</a>
    <a class="btn ghost" href="proyectos.html">Ver proyectos</a>
   </div>
   <div class="facts">
    <div><b>{len(PROJECTS)}</b><span>proyectos en el portafolio</span></div>
    <div><b>6</b><span>sectores de especialización</span></div>
    <div><b>3</b><span>líneas de servicio</span></div>
   </div>
  </div>
  <div class="stage" aria-hidden="true">
   <div class="sun"></div><div class="ring"></div><div class="dots ink"></div>
   <div class="shot s1">{img(P+"federacion-1.webp","",p,lazy=False)}</div>
   <div class="shot s3">{img(P+"lanota-1.webp","",p,lazy=False)}</div>
   <div class="shot s2">{img(P+"romance-2.webp","",p,lazy=False)}</div>
   <div class="chip"><i>{ico("check",3)}</i>Avances que puedes ver</div>
  </div>
 </div>
</section>

<section class="band alt" aria-labelledby="somos-t">
 <div class="wrap split">
  <div class="about-visual" aria-hidden="true">
   <div class="panel"></div><div class="geo disc"></div>
   {img("assets/images/nosotros-dev.webp","",p)}
   <div class="geo dots"></div>
   <div class="note"><b>De la consultoría al soporte</b>Acompañamos cada fase del proyecto.</div>
  </div>
  <div>
   <span class="tag">Quiénes somos</span>
   <h2 id="somos-t"><span class="mark">Somos</span> tecnología con propósito</h2>
   <p class="lead">Somos una empresa tecnológica enfocada en crear soluciones de software eficientes y visualmente impactantes.</p>
   <p class="muted">Nos especializamos en software personalizado que se adapta a las necesidades únicas de cada cliente. Nuestro equipo de expertos trabaja en conjunto para ofrecer aplicaciones y sistemas que optimizan costos y tiempos de entrega, con experiencias de usuario excepcionales y altamente intuitivas.</p>
   <ul class="checks"><li>Desarrollo de software personalizado</li><li>Diseño centrado en la experiencia del usuario</li><li>Automatización y optimización de procesos</li></ul>
   <p style="margin-top:1.75rem"><a class="link" href="nosotros.html">Conoce más sobre MAIUTEC {ico("arrow")}</a></p>
  </div>
 </div>
</section>

<section class="band" aria-labelledby="sec-t">
 <div class="wrap">
  <div class="head row"><div><span class="tag">Enfoque</span><h2 id="sec-t">Expertos en cada nicho</h2><p class="lead">Desarrollamos plataformas a la medida y nos convertimos en especialistas del sector de cada cliente.</p></div></div>
  <div class="sectors">{sectors}</div>
 </div>
</section>

<section class="band alt" aria-labelledby="svc-t">
 <div class="wrap">
  <div class="head row"><div><span class="tag">Servicios</span><h2 id="svc-t">Lo que hacemos por tu empresa</h2></div><a class="btn ghost" href="servicios.html">Todos los servicios {ico("arrow")}</a></div>
  <div class="svc-grid">{svcs}</div>
 </div>
</section>

<section class="band" aria-labelledby="pro-t">
 <div class="wrap">
  <div class="head row"><div><span class="tag">Proyectos</span><h2 id="pro-t">Plataformas que ya están funcionando</h2><p class="lead">Una selección del portafolio: comercio electrónico, educación, salud e información empresarial.</p></div><a class="btn ghost" href="proyectos.html">Ver los {len(PROJECTS)} proyectos {ico("arrow")}</a></div>
  <div class="bento">{feat}</div>
 </div>
</section>

<section class="band method" aria-labelledby="met-t">
 <div class="geo ring" aria-hidden="true"></div>
 <div class="wrap rel">
  <div class="head"><span class="tag">Cómo trabajamos contigo</span><h2 id="met-t">Un proceso claro, de principio a fin</h2><p class="lead">Sabes en qué va tu proyecto en cada momento: lo entiendes, lo apruebas y lo ves crecer antes del lanzamiento. Y si tu negocio cambia en el camino, el proyecto se adapta.</p></div>
  {steps(WORK_STEPS)}
 </div>
</section>
{cta(p, "Construyamos tu próximo proyecto")}
</main>
'''
    html += footer(p)
    write("index.html", html)

# ================================================================== NOSOTROS
def phero(tag, title, lead, crumbs, p=""):
    cr = f'<a href="{p}index.html">Inicio</a><span>/</span>' + crumbs
    return f'''<section class="phero">
 <div class="geo ring" style="width:520px;aspect-ratio:1;right:-140px;top:-260px" aria-hidden="true"></div>
 <div class="geo disc" style="width:220px;aspect-ratio:1;right:12%;bottom:-120px" aria-hidden="true"></div>
 <div class="geo dots" style="right:6%;top:30%" aria-hidden="true"></div>
 <div class="wrap"><nav class="crumbs" aria-label="Migas de pan">{cr}</nav><span class="tag">{tag}</span><h1>{title}</h1><p class="lead">{lead}</p></div>
</section>'''

def page_nosotros():
    p = ""
    values = [
     ("clock", "Eficiencia en costos y tiempos", "Aplicaciones y sistemas que optimizan los costos y los tiempos de entrega."),
     ("heart", "Experiencias intuitivas", "Experiencias de usuario excepcionales y altamente intuitivas."),
     ("hands", "Acompañamiento completo", "Desde la consultoría inicial hasta el soporte post-lanzamiento."),
     ("target", "Expertos en cada nicho", "Soluciones especializadas que se adaptan a cada industria."),
    ]
    vals = "".join(f'<article class="value"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></article>' for i, t, d in values)
    team = [("ux", "Diseño UI/UX", "Interfaces alineadas con la marca y centradas en el usuario."),
            ("code", "Desarrollo", "Aplicaciones móviles, sistemas web y soluciones empresariales."),
            ("compass", "Consultoría", "Requerimientos y arquitectura según las necesidades del negocio.")]
    teamh = "".join(f'<article class="value"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></article>' for i, t, d in team)
    sect = "".join(f'<span class="pill" style="font-size:.95rem;padding:.55rem 1rem">{t}</span>' for _, t, _ in SECTORS)
    html = head("Nosotros | MAIUTEC, empresa de desarrollo de software",
                "Conoce a MAIUTEC: empresa tecnológica con un equipo de expertos en diseño UI/UX, desarrollo de software a la medida y consultoría, que acompaña cada proyecto desde la consultoría inicial hasta el soporte post-lanzamiento.",
                p, "nosotros.html", "",
                "Página institucional de MAIUTEC: quiénes somos, misión, propuesta de valor, enfoque de trabajo, equipo de expertos, especialización y compromisos con el cliente. Diseño verde y blanco con formas geométricas.")
    html = add_ld(html, crumbs_ld([("Inicio", "index.html"), ("Nosotros", "nosotros.html")]),
                  {"@context": "https://schema.org", "@type": "AboutPage", "url": absu("nosotros.html"), "name": "Nosotros", "about": ORG})
    html += header("nosotros.html", p)
    html += f'''<main id="main">
{phero("Nosotros", "Tecnología que se adapta a tu negocio", "Somos una empresa tecnológica enfocada en crear soluciones de software eficientes y visualmente impactantes.", '<span aria-current="page">Nosotros</span>')}

<section class="band" aria-labelledby="q-t">
 <div class="wrap split">
  <div>
   <span class="tag">Quiénes somos</span>
   <h2 id="q-t">Software personalizado, de principio a fin</h2>
   <p class="lead">Nos especializamos en el desarrollo de software personalizado que se adapta a las necesidades únicas de cada cliente.</p>
   <p class="muted">Combinamos procesos ágiles y automatizados con un enfoque en diseño centrado en el usuario. Desde la etapa inicial de consultoría hasta el soporte post-lanzamiento, acompañamos a nuestros clientes en cada fase del proyecto, asegurándonos de que nuestras soluciones tecnológicas impulsen su éxito y crecimiento.</p>
  </div>
  <div class="about-visual" aria-hidden="true">
   <div class="panel"></div><div class="geo disc"></div>
   {img("assets/images/nosotros-dev.webp","",p)}
   <div class="geo dots"></div>
   <div class="note"><b>Procesos ágiles</b>y automatizados, con diseño centrado en el usuario.</div>
  </div>
 </div>
</section>

<section class="band" style="padding-top:0" aria-labelledby="m-t">
 <div class="wrap">
  <div class="mission">
   <div class="geo ring" aria-hidden="true"></div><div class="geo dots ink" aria-hidden="true"></div>
   <span class="tag" id="m-t">Nuestra misión</span>
   <blockquote>Entregar productos de software innovadores que no solo cumplan con las expectativas, sino que logren un impacto real y positivo en los negocios de nuestros clientes.</blockquote>
  </div>
 </div>
</section>

<section class="band alt" aria-labelledby="v-t">
 <div class="wrap split top">
  <div class="head" style="margin:0"><span class="tag">Propuesta de valor</span><h2 id="v-t">Por qué trabajar con MAIUTEC</h2><p class="lead">Unimos diseño, desarrollo y estrategia para que cada solución sea útil para el negocio y agradable para quien la usa.</p></div>
  <div class="values">{vals}</div>
 </div>
</section>

<section class="band" aria-labelledby="e-t">
 <div class="wrap split">
  <div>
   <span class="tag">Nuestro enfoque de trabajo</span>
   <h2 id="e-t">Ágil, automatizado y centrado en las personas</h2>
   <ul class="checks">
    <li>Procesos ágiles y automatizados para optimizar costos y tiempos de entrega.</li>
    <li>Diseño centrado en el usuario en cada interfaz.</li>
    <li>Acompañamiento en cada fase: consultoría, diseño, desarrollo, lanzamiento y soporte.</li>
    <li>Soluciones especializadas que se adaptan a las necesidades específicas de cada industria.</li>
   </ul>
  </div>
  <div>
   <span class="tag">Equipo de expertos</span>
   <h2>Un equipo que trabaja en conjunto</h2>
   <p class="muted">En MAIUTEC contamos con un equipo de expertos que trabaja en conjunto para ofrecer aplicaciones y sistemas eficientes, con experiencias de usuario excepcionales.</p>
   <div class="values" style="grid-template-columns:1fr">{teamh}</div>
  </div>
 </div>
</section>

<section class="band alt" aria-labelledby="t-t">
 <div class="wrap">
  <div class="head"><span class="tag">Especialización tecnológica</span><h2 id="t-t">Plataformas a la medida para cada sector</h2><p class="lead">Nos especializamos en plataformas para e-commerce, construcción, fintech, educación, gestión de productos e inventarios y CRM personalizados, entre otros.</p></div>
  <div style="display:flex;flex-wrap:wrap;gap:.6rem">{sect}</div>
 </div>
</section>

<section class="band method" aria-labelledby="s-t">
 <div class="geo ring" aria-hidden="true"></div>
 <div class="wrap rel">
  <div class="head"><span class="tag">Lo que te garantizamos</span><h2 id="s-t">Compromisos con cada cliente</h2><p class="lead">Trabajamos con metodologías ágiles, pero lo que importa es cómo lo vives tú: sin sorpresas, con avances reales y con un equipo que responde.</p></div>
  <div class="trio">
   <article class="art"><span class="k">Transparencia</span><h3>Sabes siempre en qué vamos</h3><p>Planificación clara y avances que puedes revisar en cada etapa.</p></article>
   <article class="art"><span class="k">Flexibilidad</span><h3>Si tu negocio cambia, nos adaptamos</h3><p>Ajustamos el rumbo del proyecto cuando tus necesidades lo piden.</p></article>
   <article class="art"><span class="k">Acompañamiento</span><h3>No desaparecemos al entregar</h3><p>Desde la consultoría inicial hasta el soporte post-lanzamiento.</p></article>
  </div>
 </div>
</section>

<section class="band" aria-labelledby="c-t">
 <div class="wrap split">
  <div><span class="tag">Compromiso</span><h2 id="c-t">Resultados reales y experiencias que se disfrutan</h2></div>
  <p class="lead" style="margin:0">Nuestro compromiso es que cada solución cumpla las expectativas y además tenga un impacto real y positivo en el negocio, con interfaces intuitivas para quienes las usan todos los días.</p>
 </div>
</section>
{cta(p, "Hablemos de lo que quieres construir")}
</main>
'''
    html += footer(p)
    write("nosotros.html", html)

# ================================================================== SERVICIOS
def svc_art(n, p):
    if n == 0:
        return f'''<div class="svc-art" aria-hidden="true"><div class="geo ring"></div><div class="geo dots"></div>
 {img(P+"romance-1.webp","",p).replace("<img ","<img style=\"left:8%;top:20%;width:70%\" ")}
 <div class="ui" style="right:6%;top:9%;width:38%"><b>Paleta</b><div class="sw" style="margin:.5rem 0"><i style="background:#35E878"></i><i style="background:#303536"></i><i style="background:#E9F9EF;border:1px solid #dfe6e3"></i><i style="background:#F5F7F6;border:1px solid #dfe6e3"></i></div><div style="font:700 26px/1 Archivo;font-stretch:125%">Aa</div></div>
 <div class="ui" style="right:10%;bottom:8%;width:44%"><div class="bar g" style="width:40%"></div><div class="bar" style="width:90%"></div><div class="bar" style="width:70%"></div></div>
</div>'''
    if n == 1:
        return f'''<div class="svc-art" aria-hidden="true"><div class="geo ring"></div><div class="geo dots"></div>
 {img(P+"ubacura-3.webp","",p).replace("<img ","<img style=\"left:6%;top:10%;width:64%\" ")}
 {img(P+"lanota-2.webp","",p).replace("<img ","<img style=\"right:5%;bottom:6%;width:36%\" ")}
 <div class="ui" style="left:8%;bottom:9%;width:46%"><div class="code"><b>entrega</b>.publicar()<br>→ sistema web ✓<br>→ app móvil ✓</div></div>
</div>'''
    return '''<div class="svc-art" aria-hidden="true"><div class="geo ring"></div><div class="geo dots"></div>
 <div class="ui" style="left:7%;top:10%;width:46%"><b>Requerimientos</b><div class="bar g" style="width:80%;margin-top:.75rem"></div><div class="bar" style="width:65%"></div><div class="bar" style="width:72%"></div><div class="bar" style="width:50%"></div></div>
 <div class="ui" style="right:7%;top:24%;width:40%"><b>Necesidades del negocio</b><div class="bar" style="width:90%;margin-top:.75rem"></div><div class="bar g" style="width:55%"></div></div>
 <div class="ui" style="left:14%;bottom:9%;width:72%"><b>Arquitectura</b><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:.7rem"><div class="bar g" style="height:30px;margin:0"></div><div class="bar" style="height:30px;margin:0"></div><div class="bar" style="height:30px;margin:0"></div></div></div>
</div>'''

def page_servicios():
    p = ""
    rows = ""
    for n, s in enumerate(SERVICES):
        lis = "".join(f"<li>{ico('check',2.4)}{x}</li>" for x in s["items"])
        rows += f'''<article class="svc-row" id="{s["id"]}">
 <div><span class="count">0{n+1} / 03</span><h2>{s["name"]}</h2><p class="lead">{s["short"]}</p><ul>{lis}</ul></div>
 {svc_art(n, p)}
</article>'''
    benefits = [
     ("clock", "Optimización de costos y tiempos", "Procesos ágiles y automatizados que reducen tiempos de entrega."),
     ("heart", "Experiencias intuitivas", "Diseño centrado en el usuario en cada pantalla."),
     ("hands", "Acompañamiento continuo", "De la consultoría inicial al soporte post-lanzamiento."),
     ("gift", "Avances visibles desde el inicio", "Pruebas tu plataforma por etapas, antes del lanzamiento."),
    ]
    ben = "".join(f'<article class="value"><div class="ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></article>' for i, t, d in benefits)
    process = [
     ("compass", "Consultoría", "Definimos requerimientos y arquitectura según tu negocio."),
     ("ux", "Diseño UI/UX", "Diseñamos interfaces alineadas con tu marca y tus usuarios."),
     ("code", "Construcción por etapas", "Desarrollamos por entregas cortas que puedes revisar."),
     ("check", "Pruebas y ajustes", "Validas cada avance y ajustamos lo necesario."),
     ("rocket", "Lanzamiento y soporte", "Te acompañamos también después del lanzamiento."),
    ]
    tech = [
     ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2" width="5" height="6.5" rx="2.5" fill="#F24E1E"/><rect x="12" y="2" width="5" height="6.5" rx="2.5" fill="#FF7262"/><rect x="7" y="8.5" width="5" height="6.5" rx="2.5" fill="#A259FF"/><circle cx="14.5" cy="11.75" r="2.6" fill="#1ABCFE"/><path d="M9.5 15h2.5v2.5a2.5 2.5 0 1 1-2.5-2.5z" fill="#0ACF83"/></svg>', "Figma", "Diseño de interfaces"),
     ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2h16l-1.5 17L12 22l-6.5-3z" fill="#E44D26"/><path d="M12 4v16l5-1.6L18.2 4z" fill="#F16529"/><path d="M8 7h8l-.2 2.2H10.3l.2 2h5.1l-.4 4.6L12 17l-3.2-1-.2-2.3h2l.1 1 1.3.4 1.3-.4.2-1.8H8.5z" fill="#fff"/></svg>', "HTML5", "Maquetación web"),
     ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="3" fill="#F7DF1E"/><path d="M13 17.2c.5.8 1.1 1.3 2.2 1.3.9 0 1.5-.5 1.5-1.1 0-.8-.6-1-1.6-1.5l-.6-.2c-1.6-.7-2.6-1.5-2.6-3.2 0-1.6 1.2-2.8 3.1-2.8 1.4 0 2.3.5 3 1.7l-1.6 1c-.4-.6-.7-.9-1.4-.9-.6 0-1 .4-1 .9 0 .6.4.9 1.3 1.3l.6.2c1.9.8 2.9 1.6 2.9 3.4 0 2-1.5 3-3.6 3-2 0-3.3-1-4-2.2zM6.8 17.4c.3.6.7 1 1.4 1 .7 0 1.1-.3 1.1-1.3V10h2v7.2c0 2.1-1.2 3.1-3 3.1-1.6 0-2.6-.9-3.1-1.9z" fill="#303536"/></svg>', "JavaScript", "Interactividad"),
     ('<svg viewBox="0 0 24 24" fill="none" stroke="#FF2D20" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 5.5l4-2.2 4 2.2v9l4 2.3M6.5 3.3v9.3l4 2.3 7-4V6.3l-4-2.2-4 2.2v4.6M13.5 4.1l4 2.2M13.5 8.5l4-2.2M17.5 10.9l4-2.3v4.6l-11 6.4-4-2.3"/></svg>', "Laravel", "Desarrollo backend"),
     ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="#21759B"/><circle cx="12" cy="12" r="8.6" fill="none" stroke="#fff" stroke-width="1"/><path d="M5.2 8.6l3 8.4 2.2-6.2-1-2.2M9.2 8.6h2.4M13 8.6h2.6M14 8.6l3 8.4 1.5-4.4c.5-1.4.4-2.6-.3-3.6" fill="none" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/></svg>', "WordPress", "Sitios administrables"),
     ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.8c1.6 2.6 4 4 5.6 5.8A8 8 0 1 1 6.4 7.6C8 5.8 10.4 4.4 12 1.8z" fill="#0678BE"/><path d="M8 15.5c1 1.3 2.4 2 4 2s3-.7 4-2" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/><circle cx="9.5" cy="12" r="1.3" fill="#fff"/><circle cx="14.5" cy="12" r="1.3" fill="#fff"/></svg>', "Drupal", "Portales de contenido"),
    ]
    techh = "".join(f'<div class="tech">{s}<div>{t}<small>{d}</small></div></div>' for s, t, d in tech)
    html = head("Servicios: software a la medida, UI/UX y consultoría | MAIUTEC",
                "Servicios de MAIUTEC: diseño UI/UX personalizado, desarrollo de software a la medida (apps móviles, sistemas web, soluciones empresariales) y consultoría tecnológica.",
                p, "servicios.html", "",
                "Página de servicios de MAIUTEC con tres líneas: diseño UI/UX, desarrollo de software a la medida y consultoría tecnológica. Incluye beneficios, proceso de trabajo con el cliente y tecnologías.")
    html = add_ld(html, crumbs_ld([("Inicio", "index.html"), ("Servicios", "servicios.html")]),
                  {"@context": "https://schema.org", "@graph": [
                      {"@type": "Service", "@id": absu("servicios.html") + "#" + s["id"], "name": s["name"], "description": s["short"],
                       "serviceType": s["name"], "areaServed": "Colombia", "url": absu("servicios.html") + "#" + s["id"],
                       "provider": {"@type": "Organization", "name": "MAIUTEC", "url": f"{SITE_URL}/"}} for s in SERVICES]})
    html += header("servicios.html", p)
    html += f'''<main id="main">
{phero("Servicios", "Soluciones digitales de punta a punta", "Diseñamos, desarrollamos y te orientamos para que cada plataforma resuelva una necesidad real del negocio.", '<span aria-current="page">Servicios</span>')}
<section class="band" style="padding-top:clamp(1rem,3vw,2rem)" aria-label="Servicios"><div class="wrap">{rows}</div></section>

<section class="band alt" aria-labelledby="b-t">
 <div class="wrap split top">
  <div class="head" style="margin:0"><span class="tag">Beneficios</span><h2 id="b-t">Lo que ganas al trabajar con MAIUTEC</h2><p class="lead">Software que se adapta a tu negocio, y no al revés.</p></div>
  <div class="values">{ben}</div>
 </div>
</section>

<section class="band method" aria-labelledby="p-t">
 <div class="geo ring" aria-hidden="true"></div>
 <div class="wrap rel">
  <div class="head"><span class="tag">Proceso de trabajo</span><h2 id="p-t">De la idea al producto en marcha</h2><p class="lead">Sabes siempre qué sigue, qué vas a ver y cuándo. Planificamos con eficiencia y nos adaptamos a los cambios.</p></div>
  {steps(process)}
 </div>
</section>

<section class="band" aria-labelledby="tec-t">
 <div class="wrap">
  <div class="head"><span class="tag">Tecnologías y herramientas</span><h2 id="tec-t">Herramientas con las que construimos</h2><p class="lead">Elegimos la tecnología según las necesidades de cada proyecto.</p></div>
  <div class="stack-tech">{techh}</div>
 </div>
</section>
{cta(p, "¿Qué servicio necesitas?", "Cuéntanos tu idea y te ayudamos a definir el camino: diseño, desarrollo o consultoría.")}
</main>
'''
    html += footer(p)
    write("servicios.html", html)

# ================================================================== PROYECTOS
LAYOUT = ["wide", "dark", "", "wide", "", "", "dark", "", "", ""]
ORDER = ["federacion-medica", "copifam", "romance-relax", "ubacura", "plataforma-biomedica", "equipos-soluciones-lf", "la-nota-empresarial", "mariajo", "grupo-consultor-seguros", "loint"]

def page_proyectos():
    p = ""
    cards = "".join(pcard(BY[s], p, LAYOUT[i]) for i, s in enumerate(ORDER))
    fl = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="todos" else "false"}">{t}</button>' for k, t in FILTERS)
    html = head("Proyectos | Portafolio de desarrollo de software — MAIUTEC",
                "Portafolio de MAIUTEC: e-commerce, plataformas educativas, sistemas de salud, información empresarial y sitios corporativos desarrollados a la medida.",
                p, "proyectos.html", "",
                "Portafolio de proyectos de MAIUTEC con filtros por categoría: e-commerce, educación, salud, plataformas y sitios corporativos. Tarjetas grandes con capturas reales de cada plataforma y enlace a su página de detalle.")
    html = add_ld(html, crumbs_ld([("Inicio", "index.html"), ("Proyectos", "proyectos.html")]),
                  {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Proyectos by MAIUTEC", "url": absu("proyectos.html"),
                   "mainEntity": {"@type": "ItemList", "itemListElement": [
                       {"@type": "ListItem", "position": i + 1, "url": absu(f"proyectos/{s}.html"), "name": BY[s]["name"]} for i, s in enumerate(ORDER)]}})
    html += header("proyectos.html", p)
    html += f'''<main id="main">
{phero("Proyectos", "Proyectos by MAIUTEC", "Plataformas, tiendas en línea y sistemas a la medida que diseñamos y desarrollamos para empresas de distintos sectores.", '<span aria-current="page">Proyectos</span>')}
<section class="band" aria-labelledby="pf-t">
 <div class="wrap">
  <h2 id="pf-t" class="sr">Portafolio</h2>
  <div class="filters" role="group" aria-label="Filtrar proyectos por categoría">{fl}</div>
  <p id="filter-status" class="sr" aria-live="polite"></p>
  <div class="bento">{cards}</div>
  <p class="empty">No hay proyectos en esta categoría.</p>
 </div>
</section>
{cta(p, "Tu proyecto puede ser el siguiente")}
</main>
'''
    html += footer(p, ("main.js", "projects.js"))
    write("proyectos.html", html)

def page_detail(i, pr):
    p = "../"
    seq = ORDER
    k = seq.index(pr["slug"])
    prev, nxt = BY[seq[k-1]], BY[seq[(k+1) % len(seq)]]
    facts = [("Categoría", pr["label"]), ("Tipo de solución", pr["kind"])]
    if pr.get("client"): facts.append(("Cliente", pr["client"]))
    facts.append(("Realizado junto a", pr["collab"] or "Desarrollo MAIUTEC"))
    fl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    main_img = pr["imgs"][0]
    gal = ""
    for n, (f, alt) in enumerate(pr["imgs"][1:]):
        full = " full" if (len(pr["imgs"]) - 1) % 2 == 1 and n == len(pr["imgs"]) - 2 else ""
        gal += f'<figure class="{full.strip()}"><button type="button" data-zoom="{p}{P}{f}.webp" aria-label="Ampliar: {escape(alt)}">{img(P+f+".webp", alt, p)}</button><figcaption>{escape(alt)}</figcaption></figure>'
    feats = "".join(f"<li>{ico(ic)}{t}</li>" for ic, t in pr["feats"])
    collab = f'<div class="collab">{ico("hands")}<div><small class="muted">Proyecto realizado junto a</small><br><b>{pr["collab"]}</b></div></div>' if pr["collab"] else ""
    gallery_sec = f'''<section class="band alt" aria-labelledby="g-t"><div class="wrap"><div class="head"><span class="tag">Capturas</span><h2 id="g-t">Así se ve la plataforma</h2></div><div class="gallery">{gal}</div></div></section>''' if gal else ""
    html = head(f'{pr["name"]} | Proyectos MAIUTEC', pr["desc"], p, f'proyectos/{pr["slug"]}.html', "",
                f'Página de detalle del proyecto {pr["name"]} ({pr["title"]}) en el portafolio de MAIUTEC: descripción, necesidad, solución, características, capturas y colaboradores.')
    html = add_ld(html, crumbs_ld([("Inicio", "index.html"), ("Proyectos", "proyectos.html"), (pr["name"], f'proyectos/{pr["slug"]}.html')]),
                  {"@context": "https://schema.org", "@type": "CreativeWork", "name": f'{pr["name"]}: {pr["title"]}', "description": pr["desc"],
                   "url": absu(f'proyectos/{pr["slug"]}.html'), "image": [f"{SITE_URL}/{P}{f}.webp" for f, _ in pr["imgs"]],
                   "creator": {"@type": "Organization", "name": "MAIUTEC", "url": f"{SITE_URL}/"}, "inLanguage": "es-CO"})
    html += header("proyectos.html", p)
    html += f'''<main id="main">
<section class="dhero" aria-labelledby="h1">
 <div class="geo ring" style="width:520px;aspect-ratio:1;right:-200px;top:-240px" aria-hidden="true"></div>
 <div class="wrap rel">
  <nav class="crumbs" aria-label="Migas de pan"><a href="../index.html">Inicio</a><span>/</span><a href="../proyectos.html">Proyectos</a><span>/</span><span aria-current="page">{pr["name"]}</span></nav>
  <div class="top">
   <div>
    <div class="clogo">{img(P+pr["logo"]+".webp", "Logo de " + pr["name"], p, lazy=False)}</div>
    <span class="tag">{pr["title"]}</span>
    <h1 id="h1">{pr["name"]}</h1>
    <p class="lead">{pr["desc"]}</p>
   </div>
   <dl class="facts-list">{fl}</dl>
  </div>
  <div class="showcase">
   <div class="geo ring" aria-hidden="true"></div><div class="geo dots" aria-hidden="true"></div>
   <button type="button" data-zoom="{p}{P}{main_img[0]}.webp" style="all:unset;position:relative;z-index:1;cursor:zoom-in" aria-label="Ampliar imagen principal">{img(P+main_img[0]+".webp", main_img[1], p, lazy=False)}</button>
  </div>
 </div>
</section>

<section class="band" aria-label="Necesidad y solución">
 <div class="wrap dgrid">
  <div class="dblock"><span class="tag">La necesidad</span><h2>El reto</h2><p>{pr["need"]}</p></div>
  <div class="dblock"><span class="tag">La solución</span><h2>Lo que desarrollamos</h2><p>{pr["sol"]}</p>{collab}</div>
 </div>
</section>

<section class="band" style="padding-top:0" aria-labelledby="f-t">
 <div class="wrap"><div class="head"><span class="tag">Características principales</span><h2 id="f-t">Qué incluye</h2></div><ul class="feats" role="list">{feats}</ul></div>
</section>
{gallery_sec}
<section class="band" aria-label="Otros proyectos">
 <div class="wrap pnav">
  <a href="{prev["slug"]}.html"><small>← Proyecto anterior</small><b>{prev["name"]}</b></a>
  <a class="next" href="{nxt["slug"]}.html"><small>Siguiente proyecto →</small><b>{nxt["name"]}</b></a>
 </div>
 <div class="wrap" style="margin-top:1.25rem"><a class="link" href="../proyectos.html">Ver todos los proyectos {ico("arrow")}</a></div>
</section>
{cta(p, "¿Necesitas una solución así?", "Cuéntanos tu requerimiento y diseñamos una plataforma a la medida de tu negocio.")}
</main>
'''
    html += footer(p, ("main.js", "projects.js"))
    write(f'proyectos/{pr["slug"]}.html', html)

# ================================================================== CONTACTO
def page_contacto():
    p = ""
    opts = ["Diseño UI/UX", "Sistema web", "Aplicación móvil", "E-commerce", "CRM personalizado", "Gestión de productos e inventarios", "Consultoría tecnológica", "Otro"]
    o = "".join(f"<option>{x}</option>" for x in opts)
    html = head("Contacto | Cotiza tu proyecto de software — MAIUTEC",
                "Contacta a MAIUTEC para desarrollar tu proyecto de software: escríbenos por WhatsApp al 323 489 3758 o envíanos tu requerimiento desde el formulario.",
                p, "contacto.html", "",
                "Página de contacto de MAIUTEC con formulario validado (nombre, empresa, correo, teléfono, tipo de proyecto y requerimiento), teléfono y acceso directo a WhatsApp.")
    html = add_ld(html, crumbs_ld([("Inicio", "index.html"), ("Contacto", "contacto.html")]),
                  {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contacto MAIUTEC", "url": absu("contacto.html"), "about": ORG})
    html += header("contacto.html", p)
    html += f'''<main id="main">
{phero("Contacto", "Hablemos de tu proyecto", "Queremos ayudarte a alcanzar tus objetivos. Cuéntanos qué necesitas y empecemos a trabajar juntos.", '<span aria-current="page">Contacto</span>')}
<section class="band" aria-label="Formulario e información de contacto">
 <div class="wrap contact">
  <div class="form">
   <form id="contact-form" novalidate>
    <h2 style="font-size:clamp(1.5rem,2.6vw,2rem)">Cuéntanos sobre tu proyecto</h2>
    <p class="muted" style="margin-bottom:1.75rem">Los campos marcados con * son obligatorios.</p>
    <div class="fgrid">
     <div class="field"><label for="nombre">Nombre *</label><input id="nombre" name="nombre" autocomplete="name" required><p class="err" id="e-nombre"></p></div>
     <div class="field"><label for="empresa">Empresa <span class="opt">(opcional)</span></label><input id="empresa" name="empresa" autocomplete="organization"></div>
     <div class="field"><label for="correo">Correo electrónico *</label><input id="correo" name="correo" type="email" autocomplete="email" inputmode="email" required><p class="err"></p></div>
     <div class="field"><label for="telefono">Teléfono <span class="opt">(opcional)</span></label><input id="telefono" name="telefono" type="tel" autocomplete="tel" inputmode="tel"><p class="err"></p></div>
     <div class="field full"><label for="tipo">Tipo de proyecto *</label><select id="tipo" name="tipo" required><option value="">Selecciona una opción</option>{o}</select><p class="err"></p></div>
     <div class="field full"><label for="mensaje">Descripción del requerimiento *</label><textarea id="mensaje" name="mensaje" required placeholder="¿Qué necesitas construir? ¿Para quién? ¿Tienes fechas o referencias?"></textarea><p class="err"></p></div>
     <div class="field full"><label class="consent" for="acepto"><input id="acepto" name="acepto" type="checkbox" required> <span>Acepto que MAIUTEC use estos datos para responder a mi solicitud, según la <a href="politica-de-datos.html" style="color:var(--green-ink);font-weight:600">política de tratamiento de datos</a>.</span></label><p class="err"></p></div>
    </div>
    <div class="actions"><button class="btn" type="submit">{ico("chat",1.8)} <span class="lbl">Enviar por WhatsApp</span></button><small>Se abrirá WhatsApp con tu mensaje listo para enviar.</small></div>
   </form>
   <div class="ok" role="status" aria-live="polite">
    <div class="badge">{ico("check",3)}</div>
    <h3>¡Listo!</h3>
    <p class="muted"></p>
    <div style="display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;margin-top:1.5rem">
     <a class="btn wa-send" href="{WA}" target="_blank" rel="noopener">{ico("chat",1.8)} Enviar por WhatsApp</a>
     <button class="btn ghost again" type="button">Escribir otro mensaje</button>
    </div>
   </div>
  </div>
  <aside class="side" aria-label="Información de contacto">
   <div class="box green">
    <div class="geo ring" aria-hidden="true"></div>
    <h3>¿Prefieres hablar ya?</h3>
    <p>Escríbenos por WhatsApp y cuéntanos tu idea.</p>
    <a class="btn dark" href="{WA_MSG}" target="_blank" rel="noopener" style="position:relative">{ico("chat",1.8)} Abrir WhatsApp</a>
   </div>
   <div class="box">
    <div class="line"><i>{ico("phone",1.8)}</i><div><small>Teléfono</small><a href="tel:+573234893758">{PHONE}</a></div></div>
    <div class="line"><i>{ico("chat",1.8)}</i><div><small>WhatsApp</small><a href="{WA_MSG}" target="_blank" rel="noopener">wa.me/573234893758</a></div></div>
   </div>
   <div class="box">
    <h3 style="font-size:1.1rem">¿Qué pasa después?</h3>
    <ul class="checks" style="margin-top:.75rem"><li>Revisamos tu requerimiento.</li><li>Te contactamos para entender tu negocio.</li><li>Definimos juntos requerimientos, alcance y plan de trabajo.</li></ul>
   </div>
  </aside>
 </div>
</section>
</main>
'''
    html += footer(p, ("main.js", "contact.js"))
    write("contacto.html", html)

# ================================================================== POLÍTICA DE DATOS (Ley 1581 de 2012)
# ⚠️ La ley exige identificar al responsable del tratamiento. Complete estos datos y regenere el sitio.
#    Las filas vacías no se muestran. Se recomienda que un asesor legal revise el texto final.
LEGAL = {"Razón social": "", "NIT": "", "Domicilio": "", "Correo para consultas": "", "Teléfono y WhatsApp": PHONE}
POLICY_DATE = "14 de diciembre de 2026"

def page_politica():
    p = ""
    rows = "".join(f"<div><dt>{k}</dt><dd>{escape(v)}</dd></div>" for k, v in LEGAL.items() if v)
    html = head("Política de tratamiento de datos personales | MAIUTEC",
                "Política de tratamiento de datos personales de MAIUTEC: qué datos recogemos en el formulario de contacto, para qué los usamos y cómo ejercer tus derechos según la Ley 1581 de 2012.",
                p, "politica-de-datos.html", "",
                "Página legal de MAIUTEC con la política de tratamiento de datos personales: responsable, datos recolectados, finalidades, derechos del titular y procedimiento de consultas y reclamos.")
    html = add_ld(html, crumbs_ld([("Inicio", "index.html"), ("Política de tratamiento de datos", "politica-de-datos.html")]))
    html += header("", p)
    html += f'''<main id="main">
{phero("Legal", "Política de tratamiento de datos personales", "Cómo cuidamos la información que nos compartes a través de este sitio, conforme a la Ley 1581 de 2012 y sus decretos reglamentarios.", '<span aria-current="page">Política de datos</span>')}
<section class="band" aria-label="Contenido de la política">
 <div class="wrap legal">
  <p class="muted">Última actualización: {POLICY_DATE}</p>

  <h2>1. Responsable del tratamiento</h2>
  <p>MAIUTEC es responsable del tratamiento de los datos personales recolectados a través de este sitio web.</p>
  <dl class="facts-list">{rows}</dl>

  <h2>2. Datos que recolectamos</h2>
  <p>Solo los que nos entregas voluntariamente en el formulario de contacto o por WhatsApp: nombre, empresa, correo electrónico, teléfono, tipo de proyecto y la descripción de tu requerimiento.</p>

  <h2>3. Finalidades</h2>
  <ul class="checks">
   <li>Responder tu solicitud y contactarte por el medio que indiques.</li>
   <li>Entender tu requerimiento y preparar una propuesta comercial.</li>
   <li>Hacer seguimiento a la conversación comercial que iniciaste.</li>
  </ul>
  <p>No vendemos ni cedemos tus datos a terceros. Solo podrán ser tratados por proveedores tecnológicos necesarios para operar el sitio y recibir los mensajes, con las debidas garantías.</p>

  <h2>4. Medición de visitas</h2>
  <p>Usamos Vercel Web Analytics para conocer de forma agregada cuántas personas visitan el sitio y qué páginas consultan. Esta herramienta no usa cookies ni nos permite identificar a ningún visitante.</p>

  <h2>5. Tus derechos</h2>
  <p>Como titular de los datos puedes:</p>
  <ul class="checks">
   <li>Conocer, actualizar y rectificar tus datos personales.</li>
   <li>Solicitar prueba de la autorización que nos diste.</li>
   <li>Ser informado sobre el uso que les damos.</li>
   <li>Revocar la autorización o pedir que eliminemos tus datos, cuando no exista un deber legal o contractual de conservarlos.</li>
   <li>Acceder gratuitamente a tus datos.</li>
   <li>Presentar quejas ante la Superintendencia de Industria y Comercio.</li>
  </ul>

  <h2>6. Consultas y reclamos</h2>
  <p>Puedes escribirnos por los canales indicados en el punto 1. Las consultas se atienden en un plazo máximo de diez (10) días hábiles y los reclamos en un máximo de quince (15) días hábiles, en los términos de la Ley 1581 de 2012.</p>

  <h2>7. Seguridad y conservación</h2>
  <p>Aplicamos medidas técnicas y administrativas razonables para proteger tu información, y la conservamos solo durante el tiempo necesario para cumplir las finalidades descritas.</p>

  <h2>8. Cambios a esta política</h2>
  <p>Cualquier cambio importante se publicará en esta página con su fecha de actualización.</p>
 </div>
</section>
</main>
'''
    html += footer(p)
    write("politica-de-datos.html", html)

# ================================================================== 404
def page_404():
    p = "/"  # rutas absolutas: Vercel sirve esta página en cualquier URL inexistente
    html = head("Página no encontrada | MAIUTEC", "La página que buscas no existe o cambió de dirección.", p, "404.html", "",
                "Página de error 404 de MAIUTEC con enlaces de regreso al inicio, servicios, proyectos y contacto.", noindex=True)
    html += header("", p)
    html += f'''<main id="main">
<section class="phero nf">
 <div class="geo ring" style="width:520px;aspect-ratio:1;right:-140px;top:-260px" aria-hidden="true"></div>
 <div class="geo disc" style="width:220px;aspect-ratio:1;right:12%;bottom:-120px" aria-hidden="true"></div>
 <div class="geo dots" style="right:6%;top:30%" aria-hidden="true"></div>
 <div class="wrap">
  <p class="big" aria-hidden="true">404</p>
  <h1>Esta página no existe</h1>
  <p class="lead">Puede que el enlace haya cambiado o que la dirección tenga un error. Te ayudamos a volver al camino.</p>
  <div style="display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.75rem">
   <a class="btn dark" href="{p}index.html">Ir al inicio {ico("arrow")}</a>
   <a class="btn ghost" style="color:var(--on-green);--b:rgb(30 35 34/.35)" href="{p}proyectos.html">Ver proyectos</a>
   <a class="btn ghost" style="color:var(--on-green);--b:rgb(30 35 34/.35)" href="{p}contacto.html">Contacto</a>
  </div>
 </div>
</section>
</main>
'''
    html += footer(p)
    write("404.html", html)

# ================================================================== sitemap.xml, robots.txt, vercel.json
SITEMAP_PAGES = ["index.html", "nosotros.html", "servicios.html", "proyectos.html", "contacto.html"] + \
                [f"proyectos/{s}.html" for s in ORDER] + ["politica-de-datos.html"]

def seo_files():
    from datetime import date
    today = date.today().isoformat()
    urls = "".join(f"  <url><loc>{absu(u)}</loc><lastmod>{today}</lastmod></url>\n" for u in SITEMAP_PAGES)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")

if __name__ == "__main__":
    page_index(); page_nosotros(); page_servicios(); page_proyectos(); page_contacto()
    for i, pr in enumerate(PROJECTS): page_detail(i, pr)
    page_politica(); page_404(); seo_files()
