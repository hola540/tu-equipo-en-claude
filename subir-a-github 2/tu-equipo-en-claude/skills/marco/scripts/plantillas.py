"""Convierte las plantillas HTML de la clienta en imágenes PNG.

Uso:
  python3 plantillas.py carrusel pieza.json carpeta_plantillas/ carpeta_salida/
  python3 plantillas.py stories  pieza.json carpeta_plantillas/ carpeta_salida/
  python3 plantillas.py muestra  muestra.html carpeta_plantillas/ salida.png [ancho alto]

carpeta_plantillas/ tiene estilo.css y un .html por tipo (portada, texto, cita, cierre, video,
story, story-video). Las tipografías van en carpeta_plantillas/fuentes/ y se cargan desde estilo.css.
En las plantillas: {{texto}}, {{antetitulo}}, {{subtexto}}, {{numero}}, {{palabra}}, {{foto}},
{{logo}}, {{usuario}}, {{web}}, {{nombre}}, {{n}}, {{total}}, {{toca}}. En los textos, *así* se destaca.
Los bloques con class="ajusta" encogen la letra solos hasta que caben.
Al final imprime un JSON con los archivos creados y los avisos.
"""
import html, json, os, re, shutil, sys, tempfile

AJUSTA = """
<script>
window.__ajusta = async () => {
  await document.fonts.ready;
  const avisos = [];
  for (const el of document.querySelectorAll('.ajusta')) {
    let t = parseFloat(getComputedStyle(el).fontSize), min = parseFloat(el.dataset.min || 26);
    while ((el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) && t > min) {
      t -= 2; el.style.fontSize = t + 'px';
    }
    if (el.scrollHeight > el.clientHeight + 1) avisos.push('Texto demasiado largo: ' + el.textContent.slice(0, 40));
  }
  const fams = new Set();
  document.querySelectorAll('*').forEach(e => getComputedStyle(e).fontFamily.split(',').forEach(f => fams.add(f.trim().replace(/["']/g, ''))));
  const caras = [...document.fonts].map(f => f.family.replace(/["']/g, '') + ':' + f.status);
  return {avisos, caras};
};
</script>"""

def destacar(t):
    t = html.escape(t or '').replace('\\n', '<br>').replace('\n', '<br>')
    return re.sub(r'\*(.+?)\*', r'<em class="dest">\1</em>', t)

def rellenar(plantilla, datos):
    def campo(m):
        k = m.group(1)
        v = datos.get(k, '')
        if k in ('foto', 'logo'):
            return ('file://' + os.path.abspath(v)) if v else ''
        if k in ('n', 'total'):
            return str(v)
        return destacar(str(v)) if v else ''
    # quita los bloques opcionales si su campo está vacío: <x data-si="foto">…</x> o <img data-si="foto">
    vacio = lambda k: not datos.get(k)
    plantilla = re.sub(r'<(img|br|hr)\b[^>]*data-si="(\w+)"[^>]*>', lambda m: '' if vacio(m.group(2)) else m.group(0), plantilla)
    plantilla = re.sub(r'<(\w+)\b[^>]*data-si="(\w+)"[^>]*>.*?</\1>', lambda m: '' if vacio(m.group(2)) else m.group(0), plantilla, flags=re.S)
    out = re.sub(r'\{\{(\w+)\}\}', campo, plantilla)
    return out

def navegador():
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    for opc in ({}, {'executable_path': shutil.which('google-chrome') or ''}, {'executable_path': shutil.which('chromium') or shutil.which('chromium-browser') or ''}):
        if 'executable_path' in opc and not opc['executable_path']:
            continue
        try:
            return pw, pw.chromium.launch(**opc)
        except Exception:
            continue
    pw.stop()
    raise SystemExit(json.dumps({'error': 'No hay navegador para convertir a imagen. Prueba: pip install playwright && playwright install chromium. Si no se puede, usa scripts/disenar.py.'}))

def pintar(browser, doc, carpeta, salida, W, H, transparente=False):
    tmp = os.path.join(carpeta, '._tmp_%d.html' % os.getpid())
    open(tmp, 'w').write(doc)
    page = browser.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
    try:
        page.goto('file://' + os.path.abspath(tmp))
        info = page.evaluate('window.__ajusta ? window.__ajusta() : {avisos: [], caras: []}')
        page.screenshot(path=salida, omit_background=transparente, clip={'x': 0, 'y': 0, 'width': W, 'height': H})
    finally:
        page.close(); os.remove(tmp)
    return info

def documento(carpeta, cuerpo, W, H, transparente=False):
    css = open(os.path.join(carpeta, 'estilo.css')).read() if os.path.exists(os.path.join(carpeta, 'estilo.css')) else ''
    fondo = 'background:transparent!important;' if transparente else ''
    return ('<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:%dpx;height:%dpx;overflow:hidden;%s}%s</style>%s</head><body>%s</body></html>'
            % (W, H, fondo, css, AJUSTA, cuerpo))

def plantilla(carpeta, tipo):
    for t in (tipo, {'story-video': 'video'}.get(tipo, '')):
        p = os.path.join(carpeta, t + '.html') if t else ''
        if p and os.path.exists(p):
            return open(p).read()
    raise SystemExit(json.dumps({'error': 'Falta la plantilla %s.html en %s' % (tipo, carpeta)}))

def main():
    modo, entrada, carpeta, salida = sys.argv[1:5]
    pw, br = navegador()
    hechos, avisos, caras = [], [], set()
    try:
        if modo == 'muestra':
            W, H = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (1080, 1350)
            info = pintar(br, documento(carpeta, open(entrada).read(), W, H), carpeta, salida, W, H)
            hechos.append(salida); avisos += info['avisos']; caras.update(info['caras'])
        else:
            spec = json.load(open(entrada))
            marca = spec.get('marca', {})
            os.makedirs(salida, exist_ok=True)
            items = spec['slides'] if modo == 'carrusel' else spec['stories']
            W, H = (1080, 1350) if modo == 'carrusel' else (1080, 1920)
            for i, s in enumerate(items, 1):
                tipo = s.get('tipo') or ('story' if modo == 'stories' else 'texto')
                if modo == 'stories' and tipo == 'video':
                    tipo = 'story-video'
                datos = dict(marca); datos.update(s); datos.setdefault('palabra', spec.get('palabra', ''))
                datos.update({'n': i, 'total': len(items)})
                transp = tipo in ('video', 'story-video')
                doc = documento(carpeta, rellenar(plantilla(carpeta, tipo), datos), W, H, transp)
                nombre = os.path.join(salida, '%02d%s.png' % (i, '-video-texto' if transp else ''))
                info = pintar(br, doc, carpeta, nombre, W, H, transp)
                hechos.append(nombre); avisos += ['%02d: %s' % (i, a) for a in info['avisos']]; caras.update(info['caras'])
    finally:
        br.close(); pw.stop()
    fallidas = sorted(c.split(':')[0] for c in caras if c.endswith(':error'))
    if fallidas:
        avisos.append('No se han podido cargar estas tipografías: ' + ', '.join(fallidas) + '. Revisa los archivos de fuentes/.')
    print(json.dumps({'archivos': hechos, 'tipografias': sorted(caras), 'avisos': avisos}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main()
