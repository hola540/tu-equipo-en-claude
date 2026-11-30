"""Encuentra el archivo de una tipografía para dibujar con Pillow.

Orden: 1) el archivo que diga la marca (p. ej. de la carpeta fuentes/ de su skill Mi marca visual),
2) archivos que coincidan por nombre en las carpetas que se pasen, 3) la caché,
4) las fuentes base que trae esta skill, 5) Google Fonts vía npm (@fontsource),
6) si nada funciona, DM Sans con un aviso.

Cada vez que no se usa la fuente pedida, se guarda un aviso en AVISOS para decírselo a la clienta.
"""
import os, re, glob, subprocess, tarfile, tempfile, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(AQUI, '..', 'assets', 'fuentes-base')
CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'planifica-fuentes')
AVISOS = []
_memo = {}

def slug(familia):
    return re.sub(r'[^a-z0-9]+', '-', familia.lower()).strip('-')

def _peso_de(nombre):
    n = nombre.lower()
    m = re.search(r'-(\d{3})-(normal|italic)', n)
    if m:
        return int(m.group(1)), m.group(2) == 'italic'
    pesos = [('thin', 100), ('extralight', 200), ('light', 300), ('regular', 400), ('medium', 500),
             ('semibold', 600), ('extrabold', 800), ('black', 900), ('bold', 700)]
    peso = 400
    for k, v in pesos:
        if k in n.replace('-', '').replace('_', ''):
            peso = v
    return peso, ('italic' in n or 'cursiva' in n or n.endswith('it.ttf') or n.endswith('it.otf'))

def _elige(archivos, peso, cursiva):
    if not archivos:
        return None
    def coste(a):
        p, c = _peso_de(os.path.basename(a))
        return (0 if c == cursiva else 1, abs(p - peso))
    return sorted(archivos, key=coste)[0]

def _buscar_en(carpetas, familia, peso, cursiva):
    s = slug(familia).replace('-', '')
    encontrados = []
    for c in carpetas:
        if not c or not os.path.isdir(c):
            continue
        for ext in ('ttf', 'otf', 'woff', 'woff2'):
            for a in glob.glob(os.path.join(c, '**', '*.' + ext), recursive=True):
                if s in os.path.basename(a).lower().replace('-', '').replace('_', '').replace(' ', ''):
                    encontrados.append(a)
    return _elige(encontrados, peso, cursiva)

def _npm(familia):
    s = slug(familia)
    destino = os.path.join(CACHE, s)
    if os.path.isdir(destino) and os.listdir(destino):
        return destino
    os.makedirs(destino, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        r = subprocess.run(['npm', 'pack', '@fontsource/' + s], cwd=tmp, capture_output=True, text=True, timeout=90)
        tgz = [f for f in os.listdir(tmp) if f.endswith('.tgz')]
        if r.returncode != 0 or not tgz:
            return None
        with tarfile.open(os.path.join(tmp, tgz[0])) as t:
            for m in t.getmembers():
                b = os.path.basename(m.name)
                if re.match(re.escape(s) + r'-latin-\d{3}-(normal|italic)\.woff$', b):
                    f = t.extractfile(m)
                    open(os.path.join(destino, b), 'wb').write(f.read())
        return destino if os.listdir(destino) else None
    except Exception:
        return None
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

def ruta(familia, peso=400, cursiva=False, archivo=None, carpetas=()):
    """Devuelve la ruta del archivo de fuente más parecido a lo pedido."""
    clave = (familia, peso, cursiva, archivo, tuple(carpetas))
    if clave in _memo:
        return _memo[clave]
    r = None
    if archivo:
        for c in [''] + list(carpetas):
            p = os.path.join(c, archivo) if c else archivo
            if os.path.exists(p):
                r = p
                break
        if not r:
            AVISOS.append(f'No encuentro el archivo {archivo} de {familia}; busco la fuente por su nombre.')
    if not r and familia:
        r = _buscar_en(list(carpetas) + [CACHE, BASE], familia, peso, cursiva)
    if not r and familia:
        d = _npm(familia)
        if d:
            r = _elige(glob.glob(os.path.join(d, '*.woff')), peso, cursiva)
    if not r:
        AVISOS.append(f'No he podido cargar {familia}. He usado DM Sans en su lugar.')
        r = _elige(glob.glob(os.path.join(BASE, 'dm-sans*')), peso, cursiva)
    else:
        p, c = _peso_de(os.path.basename(r))
        if cursiva and not c:
            AVISOS.append(f'{familia} no tiene cursiva disponible; he usado la normal.')
    _memo[clave] = r
    return r
