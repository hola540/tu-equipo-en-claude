"""Diseña carruseles, stories y el regalo con la marca de la clienta.

Uso:
  python3 disenar.py carrusel carrusel.json marca.json carpeta_salida/
  python3 disenar.py stories  stories.json  marca.json carpeta_salida/
  python3 disenar.py regalo   regalo.json   marca.json regalo.pdf

Las formas de cada JSON están en assets/ejemplo-*.json. En los textos, *así* marca lo que se destaca.
Al final imprime un JSON con los archivos creados y los avisos (p. ej. tipografías que no se han podido usar).
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fuentes as F

# ---------- colores ----------
def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def lum(c):
    def ch(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)

def contraste(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

class Marca:
    def __init__(self, ruta):
        self.d = json.load(open(ruta))
        self.dir = os.path.dirname(os.path.abspath(ruta))
        c = self.d.get('colores', {})
        self.principal = rgb(c.get('principal', '#2F2A28'))
        self.fondo = rgb(c.get('fondo', '#FAF7F2'))
        self.destacado = rgb(c.get('destacado', '#C9A35B'))
        self.texto = rgb(c.get('texto', '#2B2523'))
        self.claro = rgb(c.get('claro', c.get('fondo', '#FAF7F2')))
        e = self.d.get('estilo', {})
        self.alin = e.get('alineacion', 'izquierda')
        self.mayus = bool(e.get('mayusculas', False))
        self.modo = e.get('destacar', 'color')
        self.usuario_visible = e.get('usuario_visible', True)
        self.usuario = self.d.get('usuario', '')
        self.nombre = self.d.get('nombre', '')
        self.web = self.d.get('web', '')
        self.carpetas = [os.path.join(self.dir, x) for x in self.d.get('carpetas_fuentes', ['fuentes'])] + [self.dir]
        self.logo = self._ruta(self.d.get('logo'))
        self._f = {}

    def _ruta(self, p):
        if not p:
            return None
        for c in ['', self.dir]:
            q = os.path.join(c, p) if c else p
            if os.path.exists(q):
                return q
        return None

    def fuente(self, rol, tam, cursiva=False):
        spec = self.d.get(rol) or self.d.get('texto') or {}
        familia = spec.get('familia', 'DM Sans')
        peso = spec.get('peso', 700 if rol == 'titulos' else 400)
        archivo = spec.get('archivo_cursiva') if cursiva else spec.get('archivo')
        clave = (rol, tam, cursiva)
        if clave not in self._f:
            r = F.ruta(familia, peso, cursiva, archivo, self.carpetas)
            self._f[clave] = ImageFont.truetype(r, tam)
        return self._f[clave]

    def texto_sobre(self, bg):
        """Color de texto legible sobre un fondo."""
        opciones = [self.texto, self.claro, (255, 255, 255), (20, 20, 20)]
        return max(opciones, key=lambda c: (contraste(c, bg) >= 4.5, c in (self.texto, self.claro), contraste(c, bg)))

    def color_fondo(self, nombre):
        return {'principal': self.principal, 'fondo': self.fondo, 'destacado': self.destacado,
                'texto': self.texto, 'claro': self.claro}.get(nombre or 'fondo', self.fondo)

# ---------- texto enriquecido ----------
def trozos(txt):
    """'hola *mundo*. x' -> [('hola', False), ('mundo.', True/False por tramos)...] por palabras.
    Devuelve una lista de palabras; cada palabra es una lista de tramos [(texto, destacado)]
    para que la puntuación pegada a un destacado no se separe con un espacio."""
    out = []
    pegar = False
    for p in re.split(r'(\*[^*]+\*)', txt):
        if not p:
            continue
        hl = p.startswith('*') and p.endswith('*') and len(p) > 2
        p = p[1:-1] if hl else p
        for linea_i, linea in enumerate(p.split('\n')):
            if linea_i > 0:
                out.append('\n'); pegar = False
            empieza_pegado = pegar and linea[:1] not in (' ', '')
            palabras = linea.split(' ')
            for k, w in enumerate(palabras):
                if not w:
                    continue
                if k == 0 and empieza_pegado and out and out[-1] != '\n':
                    out[-1].append((w, hl))
                else:
                    out.append([(w, hl)])
            pegar = linea[-1:] not in (' ', '')
    return out

def maquetar(draw, txt, marca, rol, tam, ancho, interlineado=1.18, mayus=False):
    """Devuelve líneas [(palabras[(w,hl,font)], ancho_linea)] y alto total."""
    fn = marca.fuente(rol, tam)
    fi = marca.fuente(rol, tam, cursiva=True) if marca.modo == 'cursiva' else fn
    esp = draw.textlength(' ', font=fn)
    lineas, actual, w_act = [], [], 0
    for pal in trozos(txt):
        if pal == '\n':
            lineas.append((actual, w_act)); actual, w_act = [], 0
            continue
        tramos = []
        lw = 0
        for w, hl in pal:
            if mayus:
                w = w.upper()
            f = fi if hl else fn
            tw = draw.textlength(w, font=f)
            tramos.append((w, hl, f, tw)); lw += tw
        extra = (esp if actual else 0) + lw
        if actual and w_act + extra > ancho:
            lineas.append((actual, w_act)); actual, w_act = [], 0
            extra = lw
        actual.append((tramos, lw)); w_act += extra
    if actual:
        lineas.append((actual, w_act))
    # evita una palabra sola en la última línea
    if len(lineas) >= 2 and len(lineas[-1][0]) == 1 and len(lineas[-2][0]) > 2:
        prev, ult = lineas[-2][0], lineas[-1][0]
        mov = prev.pop()
        ult.insert(0, mov)
        lineas[-2] = (prev, sum(x[1] for x in prev) + esp * (len(prev) - 1))
        lineas[-1] = (ult, sum(x[1] for x in ult) + esp * (len(ult) - 1))
    alto_l = int(tam * interlineado)
    return lineas, alto_l * len(lineas), alto_l, esp

def ajustar(draw, txt, marca, rol, ancho, alto, tam_max, tam_min=28, mayus=False, interlineado=1.18):
    tam = tam_max
    while tam > tam_min:
        r = maquetar(draw, txt, marca, rol, tam, ancho, interlineado, mayus)
        anchos_ok = all(l[1] <= ancho for l in r[0])
        if r[1] <= alto and anchos_ok:
            return tam, r
        tam -= 4
    return tam_min, maquetar(draw, txt, marca, rol, tam_min, ancho, interlineado, mayus)

def pintar(draw, marca, maq, x, y, ancho, bg, color=None, alin=None):
    lineas, alto_total, alto_l, esp = maq
    alin = alin or marca.alin
    color = color or marca.texto_sobre(bg)
    dest = marca.destacado
    modo = marca.modo
    if modo == 'color' and contraste(dest, bg) < 2.2:
        modo = 'subrayado'
    for i, (pal, w_l) in enumerate(lineas):
        if alin == 'centro':
            cx = x + (ancho - w_l) / 2
        elif alin == 'derecha':
            cx = x + ancho - w_l
        else:
            cx = x
        cy = y + i * alto_l
        for j, (tramos, lw_pal) in enumerate(pal):
            sig_hl = j + 1 < len(pal) and pal[j + 1][0][0][1]
            for k, (w, hl, f, lw) in enumerate(tramos):
                if hl:
                    asc, desc = f.getmetrics()
                    ultimo = k == len(tramos) - 1
                    ext = esp if (ultimo and sig_hl) else 0
                    if modo == 'subrayado':
                        top = cy + asc * 0.55
                        draw.rectangle([cx - 4, top, cx + lw + 4 + ext, cy + asc + desc * 0.2], fill=dest)
                        draw.text((cx, cy), w, font=f, fill=color)
                    elif modo == 'pastilla':
                        pad = asc * 0.18
                        draw.rounded_rectangle([cx - pad, cy + pad * 0.3, cx + lw + pad + ext, cy + asc + desc * 0.6],
                                               radius=int(asc * 0.3), fill=dest)
                        draw.text((cx, cy), w, font=f, fill=marca.texto_sobre(dest))
                    else:  # color o cursiva
                        c = dest if contraste(dest, bg) >= 2.2 else color
                        draw.text((cx, cy), w, font=f, fill=c)
                else:
                    draw.text((cx, cy), w, font=f, fill=color)
                cx += lw
            cx += esp

def poner_foto(img, ruta, caja, oscurecer=0.0):
    foto = Image.open(ruta).convert('RGB')
    x0, y0, x1, y1 = caja
    foto = ImageOps.fit(foto, (x1 - x0, y1 - y0), Image.LANCZOS)
    if oscurecer:
        capa = Image.new('RGB', foto.size, (0, 0, 0))
        foto = Image.blend(foto, capa, oscurecer)
    img.paste(foto, (x0, y0))

def poner_logo(img, ruta, x, y, alto):
    lg = Image.open(ruta).convert('RGBA')
    r = alto / lg.height
    lg = lg.resize((int(lg.width * r), alto), Image.LANCZOS)
    img.paste(lg, (int(x), int(y)), lg)

def pie(draw, marca, W, H, bg, M):
    if marca.usuario_visible and marca.usuario:
        f = marca.fuente('texto', 30)
        c = marca.texto_sobre(bg)
        w = draw.textlength(marca.usuario, font=f)
        x = M if marca.alin == 'izquierda' else (W - w) / 2
        draw.text((x, H - M + 18), marca.usuario, font=f, fill=c)

# ---------- carrusel ----------
def diapositiva(marca, s, W=1080, H=1350, M=90, palabra=''):
    tipo = s.get('tipo', 'texto')
    fondo_def = {'portada': 'principal', 'cierre': 'principal'}.get(tipo, 'fondo')
    bg = marca.color_fondo(s.get('fondo', fondo_def))
    img = Image.new('RGB', (W, H), bg)
    d = ImageDraw.Draw(img)
    foto = marca._ruta(s.get('foto'))
    ancho = W - 2 * M
    if tipo == 'portada':
        y = M
        if foto and s.get('foto_fondo'):
            poner_foto(img, foto, (0, 0, W, H), 0.38)
            bg = (40, 40, 40)
        elif foto:
            poner_foto(img, foto, (0, int(H * 0.52), W, H))
        if marca.logo and s.get('logo', True):
            poner_logo(img, marca.logo, M, y, 70); y += 110
        if s.get('antetitulo'):
            fa = marca.fuente('texto', 34)
            at = s['antetitulo'].upper()
            c = marca.destacado if contraste(marca.destacado, bg) >= 2.2 else marca.texto_sobre(bg)
            aw = d.textlength(at, font=fa)
            ax = M if marca.alin == 'izquierda' else (W - aw) / 2
            d.text((ax, y), at, font=fa, fill=c); y += 70
        alto_disp = (int(H * 0.52) - y - 30) if (foto and not s.get('foto_fondo')) else (H - y - M - 120)
        tam, maq = ajustar(d, s['texto'], marca, 'titulos', ancho, alto_disp, 118, 52, marca.mayus, 1.08)
        pintar(d, marca, maq, M, y, ancho, bg)
        y += maq[1] + 24
        if s.get('subtexto') and not (foto and not s.get('foto_fondo')):
            t2, m2 = ajustar(d, s['subtexto'], marca, 'texto', ancho, 160, 40, 28)
            pintar(d, marca, m2, M, y, ancho, bg)
        if not foto or s.get('foto_fondo'):
            pie(d, marca, W, H, bg, M)
    elif tipo == 'cierre':
        palabra = s.get('palabra', palabra)
        y = int(H * 0.22)
        tam, maq = ajustar(d, s.get('texto', ''), marca, 'titulos', ancho, int(H * 0.30), 84, 44, marca.mayus, 1.12)
        pintar(d, marca, maq, M, y, ancho, bg)
        y += maq[1] + 70
        if palabra:
            fc = marca.fuente('texto', 44)
            txt = 'Comenta'
            cw = d.textlength(txt, font=fc)
            cx = M if marca.alin == 'izquierda' else (W - cw) / 2
            d.text((cx, y), txt, font=fc, fill=marca.texto_sobre(bg)); y += 76
            fp = marca.fuente('titulos', 120)
            pw = d.textlength(palabra.upper(), font=fp)
            while pw > ancho - 80:
                fp = ImageFont.truetype(fp.path, fp.size - 8); pw = d.textlength(palabra.upper(), font=fp)
            asc, desc = fp.getmetrics()
            pad = 40
            px = M + pad if marca.alin == 'izquierda' else (W - pw) / 2
            dest_bg = marca.destacado if contraste(marca.destacado, bg) >= 1.5 else marca.claro
            d.rounded_rectangle([px - pad, y, px + pw + pad, y + asc + desc + 24],
                                radius=int((asc + desc) * 0.5), fill=dest_bg)
            d.text((px, y + 10), palabra.upper(), font=fp, fill=marca.texto_sobre(dest_bg))
            y += asc + desc + 60
        if s.get('subtexto'):
            t2, m2 = ajustar(d, s['subtexto'], marca, 'texto', ancho, 200, 40, 28)
            pintar(d, marca, m2, M, y, ancho, bg)
        pie(d, marca, W, H, bg, M)
    else:  # texto / cita
        y = M + 20
        if foto:
            if s.get('foto_fondo', True):
                poner_foto(img, foto, (0, 0, W, H), 0.40)
                bg = (40, 40, 40)
            else:
                poner_foto(img, foto, (0, int(H * 0.55), W, H))
        if s.get('numero'):
            fn = marca.fuente('titulos', 150)
            c = marca.destacado if contraste(marca.destacado, bg) >= 2.2 else marca.texto_sobre(bg)
            nw = d.textlength(str(s['numero']), font=fn)
            nx = M if marca.alin == 'izquierda' else (W - nw) / 2
            d.text((nx, y), str(s['numero']), font=fn, fill=c)
            y += 200
        txt = s.get('texto', '')
        rol = 'titulos' if (len(txt) <= 140 or tipo == 'cita') else 'texto'
        alto_disp = (int(H * 0.55) - y - 30) if (foto and not s.get('foto_fondo', True)) else (H - y - M - 90)
        tmax = 76 if rol == 'titulos' else 50
        tam, maq = ajustar(d, txt, marca, rol, ancho, alto_disp, tmax, 34, marca.mayus and rol == 'titulos', 1.22)
        if not s.get('numero') and not (foto and not s.get('foto_fondo', True)):
            y = max(y, (H - maq[1]) // 2 - 40)
        pintar(d, marca, maq, M, y, ancho, bg)
        pie(d, marca, W, H, bg, M)
    return img

def carrusel(spec, marca, salida):
    os.makedirs(salida, exist_ok=True)
    archivos = []
    for i, s in enumerate(spec['slides'], 1):
        img = diapositiva(marca, s, palabra=spec.get('palabra', ''))
        p = os.path.join(salida, f'{i:02d}.png')
        img.save(p)
        archivos.append(p)
    return archivos

# ---------- stories ----------
def story(marca, s, W=1080, H=1920, palabra=''):
    M = 90
    ARR, ABA = 270, 300  # zonas que tapa Instagram
    bg = marca.color_fondo(s.get('fondo', 'fondo'))
    img = Image.new('RGB', (W, H), bg)
    d = ImageDraw.Draw(img)
    foto = marca._ruta(s.get('foto'))
    if foto:
        poner_foto(img, foto, (0, 0, W, H), 0.35)
        bg = (40, 40, 40)
    ancho = W - 2 * M
    hueco = bool(s.get('toca'))
    zona_alto = (H - ARR - ABA) * (0.52 if hueco else 0.9)
    tam, maq = ajustar(d, s.get('texto', ''), marca, 'titulos', ancho, int(zona_alto), 92, 44, marca.mayus, 1.14)
    y = ARR + 60 if hueco else ARR + (H - ARR - ABA - maq[1]) // 2
    if marca.usuario_visible and marca.usuario:
        fu = marca.fuente('texto', 30)
        uw = d.textlength(marca.usuario, font=fu)
        d.text(((W - uw) / 2 if marca.alin != 'izquierda' else M, ARR - 10), marca.usuario, font=fu, fill=marca.texto_sobre(bg))
        y += 40
    pintar(d, marca, maq, M, y, ancho, bg)
    if s.get('palabra'):
        fp = marca.fuente('titulos', 96)
        p = s['palabra'].upper()
        pw = d.textlength(p, font=fp)
        asc, desc = fp.getmetrics()
        py = y + maq[1] + 60
        px = (W - pw) / 2 if marca.alin != 'izquierda' else M
        dest_bg = marca.destacado
        d.rounded_rectangle([px - 34, py, px + pw + 34, py + asc + desc + 24], radius=int((asc + desc) * 0.5), fill=dest_bg)
        d.text((px, py + 10), p, font=fp, fill=marca.texto_sobre(dest_bg))
    return img

def stories(spec, marca, salida):
    os.makedirs(salida, exist_ok=True)
    archivos = []
    for i, s in enumerate(spec['stories'], 1):
        img = story(marca, s)
        p = os.path.join(salida, f'{i:02d}.png')
        img.save(p)
        archivos.append(p)
    return archivos

# ---------- regalo (PDF A4) ----------
def regalo(spec, marca, salida):
    W, H, M = 1240, 1754, 120
    paginas = []
    # portada
    bg = marca.principal
    img = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(img)
    foto = marca._ruta(spec.get('foto'))
    if foto:
        poner_foto(img, foto, (0, int(H * 0.55), W, H))
    y = M
    if marca.logo:
        poner_logo(img, marca.logo, M, y, 90); y += 140
    elif marca.nombre:
        d.text((M, y), marca.nombre.upper(), font=marca.fuente('texto', 34), fill=marca.texto_sobre(bg)); y += 90
    y = max(y, int(H * 0.16))
    tam, maq = ajustar(d, spec['titulo'], marca, 'titulos', W - 2 * M, int(H * 0.28), 120, 60, marca.mayus, 1.08)
    pintar(d, marca, maq, M, y, W - 2 * M, bg); y += maq[1] + 40
    if spec.get('subtitulo'):
        t2, m2 = ajustar(d, spec['subtitulo'], marca, 'texto', W - 2 * M, 220, 46, 30)
        pintar(d, marca, m2, M, y, W - 2 * M, bg)
    if not foto and marca.web:
        d.text((M, H - M), marca.web, font=marca.fuente('texto', 30), fill=marca.texto_sobre(bg))
    paginas.append(img)

    # contenido con flujo de páginas
    def nueva():
        im = Image.new('RGB', (W, H), marca.fondo)
        dd = ImageDraw.Draw(im)
        firma = marca.web or marca.nombre or marca.usuario
        if firma:
            dd.text((M, H - 90), firma, font=marca.fuente('texto', 26), fill=marca.texto_sobre(marca.fondo))
        return im, dd, M + 20
    img, d, y = nueva()
    ancho = W - 2 * M
    lim = H - 160
    bloques = []
    if spec.get('intro'):
        bloques.append(('intro', spec['intro']))
    for sec in spec.get('secciones', []):
        bloques.append(('titulo', sec['titulo']))
        if sec.get('porque'):
            bloques.append(('porque', sec['porque']))
        for p in sec.get('puntos', []):
            bloques.append(('punto', p))
    for tipo, txt in bloques:
        if tipo == 'titulo':
            m = maquetar(d, txt, marca, 'titulos', 62, ancho, 1.12, marca.mayus)
            alto = m[1] + 70
        elif tipo == 'punto':
            m = maquetar(d, txt, marca, 'texto', 36, ancho - 70, 1.35)
            alto = m[1] + 28
        else:
            m = maquetar(d, txt, marca, 'texto', 38, ancho, 1.4)
            alto = m[1] + 36
        if y + alto > lim:
            paginas.append(img); img, d, y = nueva()
        if tipo == 'titulo':
            y += 30
            d.rectangle([M, y, M + 90, y + 10], fill=marca.destacado); y += 34
            pintar(d, marca, m, M, y, ancho, marca.fondo)
            y += m[1] + 24
        elif tipo == 'punto':
            asc = m[2]
            d.rounded_rectangle([M, y + 8, M + 34, y + 42], radius=7, outline=marca.principal, width=4)
            pintar(d, marca, m, M + 70, y, ancho - 70, marca.fondo)
            y += alto
        else:
            pintar(d, marca, m, M, y, ancho, marca.fondo)
            y += alto
    paginas.append(img)

    # cierre
    bg = marca.principal
    img = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(img)
    y = int(H * 0.3)
    tam, maq = ajustar(d, spec.get('cierre', ''), marca, 'titulos', W - 2 * M, int(H * 0.3), 84, 44, marca.mayus, 1.15)
    pintar(d, marca, maq, M, y, W - 2 * M, bg); y += maq[1] + 60
    if marca.web:
        d.text((M, y), marca.web, font=marca.fuente('texto', 40), fill=marca.texto_sobre(bg))
    paginas.append(img)

    if len(paginas) > 7:
        F.AVISOS.append(f'El regalo ocupa {len(paginas) - 2} páginas de contenido: recorta puntos para dejarlo en 5 o menos.')
    paginas[0].save(salida, save_all=True, append_images=paginas[1:], resolution=150)
    previas = []
    base = os.path.splitext(salida)[0]
    for i, p in enumerate(paginas, 1):
        q = f'{base}-pagina-{i:02d}.png'
        p.save(q); previas.append(q)
    return [salida] + previas

if __name__ == '__main__':
    if len(sys.argv) < 5:
        print(__doc__); sys.exit(1)
    modo, spec_p, marca_p, salida = sys.argv[1:5]
    marca = Marca(marca_p)
    spec = json.load(open(spec_p))
    if modo == 'carrusel':
        archivos = carrusel(spec, marca, salida)
    elif modo == 'stories':
        archivos = stories(spec, marca, salida)
    elif modo == 'regalo':
        archivos = regalo(spec, marca, salida)
    else:
        print('Modo desconocido:', modo); sys.exit(1)
    usadas = sorted({os.path.basename(f.path) for f in marca._f.values()})
    print(json.dumps({'archivos': archivos, 'fuentes_usadas': usadas, 'avisos': sorted(set(F.AVISOS))}, ensure_ascii=False, indent=1))
