/* MAIUTEC — formulario de contacto
 *
 * MODO ACTUAL: WhatsApp.
 *   Al enviar, el formulario valida los datos y abre WhatsApp (https://wa.me/573234893758)
 *   con el mensaje ya escrito. El cliente solo toca «Enviar» en WhatsApp.
 *
 * PARA ACTIVAR EL ENVÍO POR CORREO MÁS ADELANTE:
 *   Escriba la URL del servicio en FORM_ENDPOINT (Formspree, Getform, una función de Vercel, etc.).
 *   El botón cambiará solo a «Enviar mensaje» y el formulario enviará un POST con JSON:
 *   { nombre, empresa, correo, telefono, tipo, mensaje }.
 *   WhatsApp seguirá disponible como respaldo en la pantalla de confirmación.
 */
{
  const FORM_ENDPOINT = ''; // p. ej. 'https://formspree.io/f/xxxxxxx'
  const WHATSAPP = '573234893758';
  const MODE = FORM_ENDPOINT ? 'email' : 'whatsapp';

  const wrap = document.querySelector('.form');
  const form = document.getElementById('contact-form');
  if (form && wrap) {
    const btn = form.querySelector('button[type=submit]');
    const hint = form.querySelector('.actions small');
    const okTitle = wrap.querySelector('.ok h3');
    const okText = wrap.querySelector('.ok p');
    const okWa = wrap.querySelector('.ok .wa-send');

    // Modo correo: el botón vuelve a ser «Enviar mensaje»
    if (MODE === 'email') {
      btn.querySelector('.lbl').textContent = 'Enviar mensaje';
      if (hint) hint.textContent = 'Te responderemos por el medio que prefieras.';
    }

    const rules = {
      nombre:   (v) => v.trim().length >= 2 || 'Escribe tu nombre (mínimo 2 caracteres).',
      correo:   (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) || 'Escribe un correo electrónico válido.',
      telefono: (v) => !v.trim() || /^[+\d][\d\s().-]{6,}$/.test(v.trim()) || 'Escribe un teléfono válido (solo números, espacios o +).',
      tipo:     (v) => !!v || 'Elige el tipo de proyecto.',
      mensaje:  (v) => v.trim().length >= 20 || 'Cuéntanos un poco más (mínimo 20 caracteres).',
      acepto:   (_, el) => el.checked || 'Debes aceptar para que podamos contactarte.',
    };

    const check = (name) => {
      const el = form.elements[name];
      if (!el) return true;
      const res = rules[name](el.value, el);
      const field = el.closest('.field');
      const err = field?.querySelector('.err');
      const ok = res === true;
      field?.classList.toggle('invalid', !ok);
      el.setAttribute('aria-invalid', String(!ok));
      if (err) err.textContent = ok ? '' : res;
      return ok;
    };

    Object.keys(rules).forEach((name) => {
      const el = form.elements[name];
      if (!el) return;
      el.addEventListener('blur', () => { if (el.value || el.type === 'checkbox') check(name); });
      el.addEventListener('input', () => { if (el.closest('.field')?.classList.contains('invalid')) check(name); });
      el.addEventListener('change', () => check(name));
    });

    const data = () => ({
      nombre: form.elements.nombre.value.trim(),
      empresa: form.elements.empresa.value.trim(),
      correo: form.elements.correo.value.trim(),
      telefono: form.elements.telefono.value.trim(),
      tipo: form.elements.tipo.value,
      mensaje: form.elements.mensaje.value.trim(),
    });

    const waLink = (d) => {
      const txt = [
        'Hola MAIUTEC, quiero hablar de un proyecto.',
        '',
        `Nombre: ${d.nombre}`,
        d.empresa && `Empresa: ${d.empresa}`,
        `Correo: ${d.correo}`,
        d.telefono && `Teléfono: ${d.telefono}`,
        `Tipo de proyecto: ${d.tipo}`,
        '',
        `Requerimiento: ${d.mensaje}`,
      ].filter((x) => x !== false && x !== undefined && x !== null).join('\n');
      return `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(txt)}`;
    };

    const showDone = (title, text) => {
      okTitle.textContent = title;
      okText.textContent = text;
      wrap.classList.add('sent');
      wrap.scrollIntoView({ block: 'start', behavior: 'smooth' });
      okWa.focus({ preventScroll: true });
    };

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const results = Object.keys(rules).map(check);
      if (results.includes(false)) {
        form.querySelector('.invalid input, .invalid select, .invalid textarea')?.focus();
        return;
      }
      const d = data();
      const link = waLink(d);
      okWa.href = link;
      const first = d.nombre.split(' ')[0];

      // ---- Modo WhatsApp: abre WhatsApp en el mismo clic (sin pasos intermedios)
      if (MODE === 'whatsapp') {
        let win = null;
        try { win = window.open(link, '_blank'); if (win) win.opener = null; } catch (_) { win = null; }
        if (win) {
          showDone(`¡Gracias, ${first}!`, 'Abrimos WhatsApp con tu mensaje listo. Solo toca «Enviar» allí. Si no se abrió, usa el botón de abajo.');
        } else {
          showDone(`Tu mensaje está listo, ${first}`, 'Tu navegador no permitió abrir WhatsApp automáticamente. Toca el botón de abajo para enviarlo.');
        }
        return;
      }

      // ---- Modo correo (cuando FORM_ENDPOINT tenga valor)
      btn.disabled = true;
      const lbl = btn.querySelector('.lbl');
      const label = lbl.textContent;
      lbl.textContent = 'Enviando…';
      try {
        const r = await fetch(FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(d) });
        if (!r.ok) throw new Error(r.status);
        showDone(`¡Gracias, ${first}!`, 'Recibimos tu mensaje y te contactaremos pronto. Si prefieres una respuesta inmediata, escríbenos por WhatsApp.');
      } catch (_) {
        showDone('No pudimos enviar el formulario', 'Hubo un problema de conexión. Tu mensaje está listo: envíalo por WhatsApp con el botón de abajo.');
      } finally {
        btn.disabled = false; lbl.textContent = label;
      }
    });

    wrap.querySelector('.ok .again')?.addEventListener('click', () => {
      form.reset();
      form.querySelectorAll('.invalid').forEach((f) => f.classList.remove('invalid'));
      wrap.classList.remove('sent');
      form.elements.nombre.focus();
    });
  }
}
