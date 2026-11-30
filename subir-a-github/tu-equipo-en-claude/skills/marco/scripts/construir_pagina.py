"""Construye la página Tu semana · Claridad con Claude (un solo HTML, funciona sin conexión).

Uso: python3 construir_pagina.py semana.json salida.html
La forma de semana.json está en assets/ejemplo-semana.json.
Pestañas: Hoy (se abre en el día de hoy), Semana (lista de días; cada día se abre y se vuelve con la flecha),
Prepara (lo que se hace de una sentada, con guiones y teleprompter), Emails y Mes (objetivo, progreso y las cuatro semanas).
Recuerda en el móvil lo que se ha marcado como hecho.
"""
import json, sys, os, base64, html, io
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
FP = os.path.join(AQUI, '..', 'assets', 'fuentes-pagina')
e = lambda x: html.escape(str(x or ''))

def b64_img(ruta, ancho=540):
    if not ruta or not os.path.exists(ruta):
        return None
    im = Image.open(ruta).convert('RGB')
    if im.width > ancho:
        im = im.resize((ancho, int(im.height * ancho / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=80, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

def font_face(familia, archivo, peso, estilo='normal'):
    p = os.path.join(FP, archivo)
    if not os.path.exists(p):
        return ''
    b = base64.b64encode(open(p, 'rb').read()).decode()
    return f"@font-face{{font-family:'{familia}';src:url(data:font/woff2;base64,{b}) format('woff2');font-weight:{peso};font-style:{estilo};font-display:swap}}"

FUENTES = ''.join([
    font_face('Anton', 'anton-latin-400-normal.woff2', 400),
    font_face('Libre Baskerville', 'libre-baskerville-latin-400-normal.woff2', 400),
    font_face('Libre Baskerville', 'libre-baskerville-latin-700-normal.woff2', 700),
    font_face('Libre Baskerville', 'libre-baskerville-latin-400-italic.woff2', 400, 'italic'),
    font_face('Libre Baskerville', 'libre-baskerville-latin-700-italic.woff2', 700, 'italic'),
    font_face('Instrument Sans', 'instrument-sans-latin-400-normal.woff2', 400),
    font_face('Instrument Sans', 'instrument-sans-latin-600-normal.woff2', 600),
    font_face('Caveat', 'caveat-latin-600-normal.woff2', 600),
])

CSS = """
:root{--crema:#FBF8F3;--papel:#F5F0EB;--marron:#372520;--tinta:#311F19;--suave:#6E534A;--lila:#E3CAE8;--lila2:#F1E5F3;--acento:#7B4B8A;--rojo:#F94834;--linea:#3725201f;--blanco:#fff;--sombra:0 1px 2px #3725200f,0 8px 24px -8px #37252024;color-scheme:light}
*{box-sizing:border-box}html,body{margin:0;background:var(--crema);color:var(--tinta);font:16px/1.55 'Instrument Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:640px;margin:0 auto;padding:20px 18px 120px}
.barra{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.barra .b{font:400 26px/1 Anton,Impact,sans-serif;color:var(--rojo);letter-spacing:.02em}
.barra .n{font:600 12px 'Instrument Sans';color:var(--suave)}
h1{font:700 clamp(32px,8vw,44px)/1.05 'Libre Baskerville',Georgia,serif;letter-spacing:-.03em;color:var(--marron);margin:0}
.sub{font:italic 400 16px/1.35 'Libre Baskerville',Georgia,serif;color:var(--suave);margin:6px 0 18px}.sub b{font:600 15px 'Instrument Sans';font-style:normal;color:var(--acento)}
h2{font:700 26px/1.1 'Libre Baskerville',Georgia,serif;letter-spacing:-.03em;color:var(--marron);margin:4px 0 14px}
h3{font:700 17px/1.2 'Libre Baskerville',Georgia,serif;letter-spacing:-.02em;color:var(--marron);margin:26px 0 10px}
h3 .tm{font:400 13px 'Instrument Sans';color:var(--suave);margin-left:6px}
.vista{display:none}.vista.on{display:block}
.tarjeta{background:var(--blanco);border-radius:18px;box-shadow:var(--sombra);padding:18px;margin-bottom:12px}
.tipo{display:inline-flex;background:var(--lila2);color:var(--acento);border-radius:99px;padding:3px 10px;font-size:12px;font-weight:600}
.gancho{font:italic 400 20px/1.3 'Libre Baskerville',Georgia,serif;color:var(--marron);margin:10px 0}
.det{font-size:14.5px;color:var(--suave)}.det b{color:var(--marron)}
details{background:var(--papel);border-radius:14px;padding:0 12px;margin-top:10px}summary{padding:10px 0;font-size:14px;font-weight:600;color:var(--acento);cursor:pointer}
details pre{white-space:pre-wrap;font:inherit;font-size:14px;margin:0 0 12px}
.tira{display:flex;gap:10px;overflow-x:auto;margin:12px -18px 0;padding:0 18px 8px;scroll-snap-type:x mandatory}
.tira img{flex:none;border-radius:10px;box-shadow:var(--sombra);scroll-snap-align:start}.tira.c img{width:200px;height:250px}.tira.s img{width:135px;height:240px}
.nota{font:600 19px/1.2 Caveat,cursive;color:var(--rojo);transform:rotate(-2deg);display:inline-block;margin-top:8px}
.st{display:flex;gap:12px;padding:10px 0;border-top:1px solid var(--linea);align-items:flex-start}
.st input,.chk input{appearance:none;-webkit-appearance:none;width:22px;height:22px;border:1.6px solid var(--marron);border-radius:7px;flex:none;margin-top:2px;display:grid;place-items:center;cursor:pointer}
.st input:checked,.chk input:checked{background:var(--acento);border-color:var(--acento)}
.st input:checked::after,.chk input:checked::after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}
.st .d{font-size:14px}.st.hecho .d{opacity:.45;text-decoration:line-through}
.toca{display:inline-block;margin-top:5px;background:var(--lila2);color:var(--acento);font-size:12px;font-weight:600;padding:2px 9px;border-radius:99px}
.cap{background:var(--blanco);border-radius:18px;box-shadow:var(--sombra);padding:16px;margin:12px 0}
.cap .t{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:14px;color:var(--marron)}
.cap pre{white-space:pre-wrap;font:inherit;font-size:14px;margin:10px 0 0}
button{font:inherit;cursor:pointer}
.copiar,.tp{font-size:12px;font-weight:600;border:0;background:var(--marron);color:#fff;padding:7px 13px;border-radius:10px}
.tp{margin:4px 0 12px}
.palabra{display:inline-block;background:var(--lila);color:var(--marron);font-weight:600;font-size:14px;padding:5px 14px;border-radius:99px;margin-top:6px}
.hecho-btn{display:block;width:100%;padding:15px;font-size:15px;font-weight:600;margin-top:18px;border:0;border-radius:14px;background:var(--marron);color:#fff}
.hecho-btn.si{background:var(--lila2);color:var(--acento)}
.dia{display:grid;grid-template-columns:56px 1fr 18px;gap:12px;align-items:center;background:var(--blanco);border-radius:18px;box-shadow:var(--sombra);padding:14px;margin-bottom:10px;cursor:pointer}
.dia .dw{font:400 22px/1 Anton,Impact,sans-serif;color:var(--marron)}.dia .dw small{display:block;font:600 11px 'Instrument Sans';color:var(--suave);margin-top:4px}
.dia .k{font-size:12px;font-weight:600;color:var(--acento)}.dia .h{font:italic 400 15px/1.3 'Libre Baskerville',Georgia,serif;color:var(--marron)}
.dia .fl{color:var(--suave);font-size:18px}.dia.hoy{box-shadow:0 0 0 2px var(--acento),var(--sombra)}.dia.hecho{opacity:.45}
.volver{display:inline-flex;align-items:center;gap:10px;border:0;background:none;padding:0;margin:0 0 10px;color:var(--marron);font-weight:600;font-size:14px}
.volver i{width:38px;height:38px;border-radius:50%;background:var(--rojo);color:#fff;display:grid;place-items:center;font-style:normal;font-size:20px}
.todo div{background:var(--lila2);border-radius:16px;padding:12px 14px;font-size:14px;margin-bottom:8px}.todo b{display:block;color:var(--marron)}
.sem{background:var(--blanco);border-radius:18px;box-shadow:var(--sombra);padding:16px;margin-bottom:12px}
.sem h4{font:700 18px 'Libre Baskerville',Georgia,serif;margin:0;color:var(--marron)}.sem .pq{font-size:13px;font-weight:600;color:var(--acento);margin:2px 0 6px}
.sem .l{font-size:13.5px;padding:6px 0;border-top:1px solid var(--linea)}.sem .l i{display:block;font-family:'Libre Baskerville',Georgia,serif;color:var(--marron)}
.sem.actual{box-shadow:0 0 0 2px var(--acento),var(--sombra)}
.big{font:400 56px/1 Anton,Impact,sans-serif;color:var(--marron)}.big span{font:400 16px 'Instrument Sans';color:var(--suave);margin-left:8px}
.medidor{height:12px;background:var(--papel);border-radius:99px;overflow:hidden;margin:12px 0 6px}.medidor i{display:block;height:100%;background:var(--rojo);border-radius:99px}
.veredicto{font:italic 400 16px/1.4 'Libre Baskerville',Georgia,serif;color:var(--marron);margin-top:10px}
table.pg{width:100%;border-collapse:collapse;font-size:13.5px;margin-top:8px}table.pg th{text-align:left;font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:var(--acento);padding:0 0 6px}table.pg td{padding:7px 0;border-top:1px solid var(--linea)}
.chk{display:flex;gap:12px;padding:10px 0;border-top:1px solid var(--linea)}.chk .t{font-weight:600;color:var(--marron)}.chk .d{font-size:14px}
.atras{background:var(--lila2);border-radius:14px;padding:10px 14px;font-size:14px;margin-bottom:12px;display:none}
.movs{background:var(--papel);border-radius:18px;padding:16px;margin-top:28px;font-size:14px}.movs b{display:block;color:var(--marron);margin-bottom:6px;font-family:'Libre Baskerville',Georgia,serif}.movs div{padding:3px 0}
.pestanas{position:fixed;left:0;right:0;bottom:0;background:#FBF8F3f2;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-top:1px solid var(--linea);display:flex;justify-content:space-around;padding:6px 6px max(8px,env(safe-area-inset-bottom))}
.pestanas button{border:0;background:none;font-size:12.5px;font-weight:600;color:var(--suave);padding:9px 10px;border-radius:10px}.pestanas button.on{color:var(--acento)}
.pie{text-align:center;font-size:12px;color:var(--suave);margin-top:30px}
#tele{position:fixed;inset:0;background:#000;color:#fff;z-index:50;display:none;flex-direction:column}#tele.on{display:flex}
#tele .bar{display:flex;gap:8px;padding:10px 14px;background:#111}#tele .bar button{background:#333;color:#fff;border:0;border-radius:99px;padding:8px 12px;font-weight:600;font-size:13px}
#tele .txt{flex:1;overflow:hidden;position:relative}#tele pre{white-space:pre-wrap;font:600 34px/1.35 'Instrument Sans',sans-serif;padding:40vh 24px 60vh;margin:0}
#tele .mid{position:absolute;left:0;right:0;top:40vh;border-top:2px solid var(--rojo);opacity:.6}
"""

def pieza_html(p, did, i):
    h = f'<div class="tarjeta"><span class="tipo">{e(p.get("tipo"))}{(" · " + e(p["etiqueta"])) if p.get("etiqueta") else ""}</span>'
    h += f'<p class="gancho">"{e(p.get("gancho"))}"</p><div class="det">'
    for k, lab in (('grabar', 'Graba'), ('sonido', 'Sonido'), ('pantalla', 'En pantalla'), ('duracion', 'Duración'), ('formato', 'Formato')):
        if p.get(k):
            h += f'<b>{lab}:</b> {e(p[k])}<br>'
    h += '</div>'
    if p.get('rapida'):
        h += f'<details><summary>¿Sin tiempo? La versión de cinco segundos</summary><pre>{e(p["rapida"])}</pre></details>'
    if p.get('guion'):
        h += (f'<details><summary>Dilo así</summary><pre>{e(p["guion"])}</pre>'
              '<button class="tp" data-tp>Teleprompter</button></details>')
    imgs = [b64_img(x) for x in p.get('imagenes', [])]
    imgs = [x for x in imgs if x]
    if imgs:
        h += '<div class="tira c">' + ''.join(f'<img src="{x}" alt="diapositiva">' for x in imgs) + '</div>'
        h += '<span class="nota">diseñado con tu marca · descarga las de tamaño completo</span>'
    if p.get('diapositivas'):
        filas = ''.join(f'<div class="st"><b style="color:var(--rojo)">{n}</b><div class="d">{e(t)}</div></div>' for n, t in enumerate(p['diapositivas'], 1))
        h += f'<details><summary>Texto de las diapositivas</summary>{filas}</details>'
    h += '</div>'
    if p.get('caption'):
        h += f'<div class="cap"><div class="t">Caption <button class="copiar">Copiar</button></div><pre>{e(p["caption"])}</pre></div>'
    return h

def dia_html(d, hora, contexto):
    did = d['id']
    h = ''
    st = d.get('stories') or {}
    if st.get('lista') or st.get('imagenes'):
        h += f'<h3>Stories <span class="tm">súbelas todas juntas a las {e(hora)} y déjalas caducar</span></h3>'
        imgs = [b64_img(x, 360) for x in st.get('imagenes', [])]
        imgs = [x for x in imgs if x]
        if imgs:
            h += '<div class="tira s">' + ''.join(f'<img src="{x}" alt="story">' for x in imgs) + '</div>'
            h += '<span class="nota">pon el sticker en el hueco de cada una</span>'
        for j, s in enumerate(st.get('lista', [])):
            cid = f'{contexto}-st-{did}-{j}'
            texto = s.get('ensena', '')
            if s.get('texto'):
                texto += (' · Texto: ' if texto else '') + s['texto']
            h += (f'<div class="st"><input type="checkbox" id="{cid}" data-k="st-{did}-{j}"><label for="{cid}"><div class="d">{e(texto)}</div>'
                  + (f'<span class="toca">{e(s.get("toca"))}</span>' if s.get('toca') else '') + '</label></div>')
    piezas = d.get('piezas', [])
    if piezas:
        h += '<h3>Publicación</h3>' if len(piezas) == 1 else '<h3>Publicaciones</h3>'
        for i, p in enumerate(piezas):
            h += pieza_html(p, did, i)
    if d.get('palabra'):
        h += f'<div class="palabra">comenta {e(d["palabra"])}</div>'
    h += f'<button class="hecho-btn" data-hecho="{did}">Marcar hecho</button>'
    return h

def datos_marco(sem):
    """Resumen corto de la semana en JSON, al principio de la página, para que CLARA lo lea cada mañana."""
    from datetime import date, timedelta
    try:
        ini = date.fromisoformat(sem.get('inicio', ''))
    except Exception:
        ini = None
    pre = sem.get('prepara') or {}
    dias = []
    for i, d in enumerate(sem['dias']):
        st = d.get('stories') or {}
        lista = st.get('lista') or [] if isinstance(st, dict) else []
        dias.append({
            'fecha': (ini + timedelta(days=i)).isoformat() if ini else d.get('fecha'),
            'dia': d.get('dia'),
            'publica': [f"{p.get('tipo','')}: {p.get('gancho','')}" for p in d.get('piezas', [])],
            'palabra': d.get('palabra'),
            'stories': (lista[0].get('texto') if lista else '') or '',
            'prepara_hoy': d.get('prepara_hoy', []),
        })
    datos = {'semana': sem.get('semana'), 'inicio': sem.get('inicio'), 'para_que': sem.get('para_que'),
             'dia_grabar': pre.get('dia_grabar'), 'grabar': [g.get('titulo') for g in pre.get('graba', [])],
             'pendiente': pre.get('una_vez', []) + pre.get('pendiente', []),
             'dias': dias}
    return json.dumps(datos, ensure_ascii=False).replace('</', '<\\/')

def construir(sem, salida):
    dias = sem['dias']
    hora = sem.get('hora', '9:30')
    out = ['<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">\n<!-- MARCO: datos de la semana para CLARA -->\n<script type="application/json" id="marco-datos">' + datos_marco(sem) + '</script>\n',
           '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">',
           '<title>Tu semana · Claridad con Claude</title><style>', FUENTES, CSS, '</style></head><body><div class="wrap">',
           f'<div class="barra"><span class="b">TU SEMANA</span><span class="n">{e(sem.get("negocio"))}</span></div>',
           f'<h1 id="titulo">Hoy</h1><p class="sub">Claridad con Claude<span id="etqw"> · <b id="etq"></b></span></p>']
    # HOY
    out.append('<div class="vista on" id="v-hoy"><div class="atras" id="atras"></div>')
    for d in dias:
        out.append(f'<section class="hoy-dia" data-id="{d["id"]}"><h2>{e(d["dia"])}{(" " + e(d.get("fecha"))) if d.get("fecha") else ""}</h2>{dia_html(d, hora, "h")}</section>')
    out.append('</div>')
    # SEMANA (lista + detalle con flecha)
    out.append(f'<div class="vista" id="v-semana"><div id="lista"><h2>Semana {e(sem.get("semana", ""))}{(" de " + str(sem["de"])) if sem.get("de") else ""}</h2>')
    if sem.get('para_que'):
        out.append(f'<p class="sub" style="margin-top:-8px">{e(sem["para_que"])}</p>')
    for d in dias:
        inner = ''.join(f'<div class="k">{e(p.get("tipo"))}</div><div class="h">"{e(p.get("gancho"))}"</div>' for p in d.get('piezas', []))
        if not inner:
            inner = '<div class="k">Solo stories</div>'
        out.append(f'<div class="dia" data-abre="{d["id"]}"><div class="dw">{e(d["dia"][:3].upper())}<small>{e(d.get("fecha"))}</small></div><div>{inner}</div><div class="fl">›</div></div>')
    if sem.get('stories_linea'):
        out.append(f'<div class="todo" style="margin-top:14px"><div><b>Stories cada día a las {e(hora)}</b>{e(sem["stories_linea"])}</div></div>')
    out.append('</div>')
    for d in dias:
        out.append(f'<section class="det-dia" data-id="{d["id"]}" style="display:none"><button class="volver" data-volver><i>←</i>Semana</button>'
                   f'<h2>{e(d["dia"])}{(" " + e(d.get("fecha"))) if d.get("fecha") else ""}</h2>{dia_html(d, hora, "s")}</section>')
    out.append('</div>')
    # PREPARA
    pr = sem.get('prepara', {})
    out.append('<div class="vista" id="v-prepara"><h2>Antes de empezar</h2><p class="sub" style="margin-top:-8px">De una sentada. Márcalo según lo tengas.</p>')
    n = 0
    for t in pr.get('reune', []):
        out.append(f'<div class="chk"><input type="checkbox" id="p{n}" data-k="p{n}"><label for="p{n}"><div class="t">Reúne</div><div class="d">{e(t)}</div></label></div>'); n += 1
    if pr.get('graba'):
        out.append(f'<h3>Graba de una sentada{(" · " + e(pr["dia_grabar"])) if pr.get("dia_grabar") else ""}</h3>')
        for g in pr['graba']:
            gu = (f'<details><summary>Dilo así</summary><pre>{e(g["guion"])}</pre><button class="tp" data-tp>Teleprompter</button></details>' if g.get('guion') else '')
            out.append(f'<div class="chk"><input type="checkbox" id="p{n}" data-k="p{n}"><label for="p{n}"><div class="t">{e(g.get("titulo"))}</div><div class="d">{e(g.get("detalle"))}</div>{gu}</label></div>'); n += 1
    if pr.get('una_vez'):
        out.append('<h3>Prepara una vez</h3>')
        for t in pr['una_vez']:
            out.append(f'<div class="chk"><input type="checkbox" id="p{n}" data-k="p{n}"><label for="p{n}"><div class="d">{e(t)}</div></label></div>'); n += 1
    out.append('</div>')
    # EMAILS
    out.append('<div class="vista" id="v-emails"><h2>Emails de la semana</h2>')
    if sem.get('emails'):
        for m in sem['emails']:
            out.append(f'<div class="cap"><div class="t">{e(m.get("cuando"))} <button class="copiar">Copiar</button></div>'
                       f'<p class="gancho" style="font-size:17px;margin:8px 0 0">{e(m.get("asunto"))}</p><pre>{e(m.get("cuerpo"))}</pre></div>')
    else:
        out.append('<p>Esta semana no hay emails.</p>')
    out.append('</div>')
    # MES
    mes = sem.get('mes') or {}
    pg = sem.get('progreso') or {}
    out.append('<div class="vista" id="v-mes">')
    if mes.get('frase'):
        out.append(f'<p class="sub" style="margin-top:-8px">{e(mes["frase"])}</p>')
    meta = pg.get('meta') or mes.get('meta')
    llevo = pg.get('llevo', mes.get('llevo', 0)) or 0
    if meta:
        pct = max(0, min(100, round(100 * float(llevo) / float(meta))))
        out.append(f'<div class="tarjeta"><div class="big">{e(llevo)}<span>de {e(meta)} {e(pg.get("objetivo") or mes.get("objetivo_corto", ""))}</span></div>'
                   f'<div class="medidor"><i style="width:{pct}%"></i></div>')
        if pg.get('veredicto'):
            out.append(f'<p class="veredicto">{e(pg["veredicto"])}</p>')
        if pg.get('semanas'):
            out.append('<table class="pg"><tr><th>Semana</th><th>Objetivo</th><th>Lista</th><th>Días publicados</th></tr>')
            for s in pg['semanas']:
                out.append(f'<tr><td>{e(s.get("n"))}</td><td>{e(s.get("valor", "·"))}</td><td>{e(s.get("lista", "·"))}</td><td>{e(s.get("dias", "·"))}</td></tr>')
            out.append('</table>')
        out.append('</div>')
    if mes.get('todo_el_mes'):
        out.append('<div class="todo">' + ''.join(f'<div><b>{e(t)}</b>{e(b)}</div>' for t, b in mes['todo_el_mes']) + '</div>')
    for w in mes.get('semanas', []):
        cls = ' actual' if str(w.get('n')) == str(sem.get('semana')) else ''
        out.append(f'<div class="sem{cls}"><h4>Semana {e(w.get("n"))}{(" · " + e(w.get("fechas"))) if w.get("fechas") else ""}</h4>'
                   f'<div class="pq">{e(w.get("para_que"))}{(" · comenta " + e(w["cta"])) if w.get("cta") else ""}</div>')
        for g in w.get('ganchos', []):
            if isinstance(g, (list, tuple)):
                out.append(f'<div class="l"><b>{e(g[0])}</b><i>"{e(g[1])}"</i></div>')
            else:
                out.append(f'<div class="l">{e(g)}</div>')
        if w.get('emails'):
            out.append(f'<div class="l"><b>Emails:</b> {e(w["emails"])}</div>')
        out.append('</div>')
    if not mes and not meta:
        out.append('<p>El mes aparece aquí después de la reunión mensual.</p>')
    out.append('</div>')
    out.append('<div class="movs"><b>Si la semana se tuerce</b><div>¿Te saltas un día? Escríbeme "me he saltado un día" y muevo la semana.</div>'
               '<div>¿Sin tiempo para grabar? Cada reel tiene su versión de cinco segundos.</div>'
               '<div>¿Quieres cambiar una diapositiva? Dime cuál y qué pone.</div>'
               '<div>¿Atascada? Escríbeme "estoy atascada".</div>'
               '<div>El domingo, "planifica mi semana" en el chat del mes.</div></div>')
    out.append('<p class="pie">Claridad con Claude</p></div>')
    out.append('<div id="tele"><div class="bar"><button data-tplay>Empezar</button><button data-tlento>Más lento</button>'
               '<button data-trapido>Más rápido</button><button data-tinicio>Desde el principio</button>'
               '<button data-tcerrar style="margin-left:auto">Cerrar</button></div><div class="txt"><div class="mid"></div><pre id="ttxt"></pre></div></div>')
    out.append('<nav class="pestanas"><button data-tab="hoy" class="on">Hoy</button><button data-tab="semana">Semana</button>'
               '<button data-tab="prepara">Prepara</button><button data-tab="emails">Emails</button><button data-tab="mes">Mes</button></nav>')
    ids = json.dumps([d['id'] for d in dias]); labs = json.dumps({d['id']: d['dia'] for d in dias}, ensure_ascii=False)
    out.append('<script>(function(){var IDS=' + ids + ',LAB=' + labs + ',INI="' + e(sem.get('inicio', '')) + '",KEY="tusemana-' + e(sem.get('slug', 'semana')) + '";'
               + r'''
var st={};try{st=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(x){}
function guarda(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(x){}}
function hoyIdx(){if(!INI)return 0;var s=new Date(INI+"T00:00:00"),n=new Date();n.setHours(0,0,0,0);var i=Math.round((n-s)/864e5);return Math.max(0,Math.min(IDS.length-1,i))}
var cur=hoyIdx();
function pintaHechos(){document.querySelectorAll("[data-hecho]").forEach(function(b){var k="hecho-"+b.dataset.hecho;b.classList.toggle("si",!!st[k]);b.textContent=st[k]?"Hecho · toca para deshacer":"Marcar hecho"});
 document.querySelectorAll(".dia").forEach(function(t,j){t.classList.toggle("hecho",!!st["hecho-"+IDS[j]]);t.classList.toggle("hoy",j===hoyIdx()&&!!INI)});
 var t=hoyIdx(),pend=0;for(var k=0;k<t;k++)if(!st["hecho-"+IDS[k]])pend++;var a=document.getElementById("atras");
 if(a){a.style.display=pend>0?"block":"none";a.textContent=pend+(pend===1?" día sin marcar. ¿Lo publicaste? Márcalo. ¿Te lo saltaste? Escríbeme \"me he saltado un día\".":" días sin marcar. ¿Los publicaste? Márcalos. ¿Te los saltaste? Escríbeme \"me he saltado un día\".")}}
function verHoy(i){cur=i;document.querySelectorAll(".hoy-dia").forEach(function(s,j){s.style.display=j===i?"block":"none"});
 document.getElementById("etq").textContent=LAB[IDS[i]]+(i===hoyIdx()&&INI?" · hoy":"")}
function pest(t){document.querySelectorAll(".vista").forEach(function(v){v.classList.toggle("on",v.id==="v-"+t)});
 document.querySelectorAll(".pestanas button").forEach(function(b){b.classList.toggle("on",b.dataset.tab===t)});
 document.getElementById("titulo").textContent={hoy:"Hoy",semana:"Tu semana",prepara:"Prepara",emails:"Emails",mes:"Tu mes"}[t];
 document.getElementById("etqw").style.display=t==="hoy"?"inline":"none";if(t==="semana")cierraDia();window.scrollTo(0,0)}
function abreDia(id){document.getElementById("lista").style.display="none";document.querySelectorAll(".det-dia").forEach(function(s){s.style.display=s.dataset.id===id?"block":"none"});window.scrollTo(0,0)}
function cierraDia(){document.getElementById("lista").style.display="block";document.querySelectorAll(".det-dia").forEach(function(s){s.style.display="none"})}
document.querySelectorAll(".pestanas button").forEach(function(b){b.onclick=function(){pest(b.dataset.tab)}});
document.querySelectorAll("[data-abre]").forEach(function(t){t.onclick=function(){abreDia(t.dataset.abre)}});
document.querySelectorAll("[data-volver]").forEach(function(b){b.onclick=function(){cierraDia();window.scrollTo(0,0)}});
document.querySelectorAll("[data-hecho]").forEach(function(b){b.onclick=function(){var k="hecho-"+b.dataset.hecho;st[k]=!st[k];guarda();pintaHechos()}});
document.querySelectorAll("input[type=checkbox]").forEach(function(i){var k=i.dataset.k;var fila=i.closest(".st");
 function sync(){document.querySelectorAll('input[data-k="'+k+'"]').forEach(function(o){o.checked=!!st[k];var f=o.closest(".st");if(f)f.classList.toggle("hecho",!!st[k])})}
 i.checked=!!st[k];if(fila)fila.classList.toggle("hecho",i.checked);i.onchange=function(){st[k]=i.checked;guarda();sync()}});
document.querySelectorAll(".copiar").forEach(function(b){b.onclick=function(){var t=b.closest(".cap").querySelector("pre").textContent;
 function ok(){b.textContent="Copiado";setTimeout(function(){b.textContent="Copiar"},1500)}if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,ok);else ok()}});
var x0=null,vh=document.getElementById("v-hoy");vh.addEventListener("touchstart",function(ev){x0=ev.touches[0].clientX});
vh.addEventListener("touchend",function(ev){if(x0==null)return;var dx=ev.changedTouches[0].clientX-x0;if(Math.abs(dx)>70)verHoy(Math.max(0,Math.min(IDS.length-1,cur+(dx<0?1:-1))));x0=null});
var T=document.getElementById("tele"),TT=document.getElementById("ttxt"),vel=38,va=false,y=0,ult=0;
function paso(ts){if(!va)return;if(ult)y+=(ts-ult)/1000*vel;ult=ts;TT.style.transform="translateY(-"+y+"px)";if(y<TT.scrollHeight)requestAnimationFrame(paso);else va=false}
function play(){va=!va;ult=0;T.querySelector("[data-tplay]").textContent=va?"Pausa":"Empezar";if(va)requestAnimationFrame(paso)}
document.querySelectorAll("[data-tp]").forEach(function(b){b.onclick=function(ev){ev.preventDefault();TT.textContent=b.parentNode.querySelector("pre").textContent;y=0;va=false;ult=0;TT.style.transform="translateY(0)";T.classList.add("on");T.querySelector("[data-tplay]").textContent="Empezar"}});
T.querySelector("[data-tplay]").onclick=play;TT.onclick=play;
T.querySelector("[data-tlento]").onclick=function(){vel=Math.max(14,vel-6)};T.querySelector("[data-trapido]").onclick=function(){vel=Math.min(90,vel+6)};
T.querySelector("[data-tinicio]").onclick=function(){y=0;ult=0;TT.style.transform="translateY(0)"};
T.querySelector("[data-tcerrar]").onclick=function(){va=false;T.classList.remove("on")};
verHoy(cur);pintaHechos();
})();</script></body></html>''')
    open(salida, 'w').write('\n'.join(out))
    return salida

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    sem = json.load(open(sys.argv[1]))
    print('creada', construir(sem, sys.argv[2]))
