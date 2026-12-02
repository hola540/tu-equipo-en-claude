# El diseño: carruseles, stories y regalo

Diseñas con **su plantilla**: unas páginas HTML con su maqueta, sus colores y sus letras, que `scripts/plantillas.py` convierte en imágenes. Se hace una vez, se guarda en La Consola y cada semana solo cambias textos y fotos. Así todo sale siempre igual y parece suyo.

Necesitas poder ejecutar código. Si no puedes, dilo antes de empezar: "Desde aquí no puedo diseñar las imágenes. Te dejo el texto de cada diapositiva y tus colores para que lo montes en Canva." Y entrégalo así.

## 0 · Lo que necesitas antes de diseñar

| Necesitas | De dónde |
|---|---|
| Su marca: colores, letras y cómo son sus piezas | `perfil/marca` en La Consola (skill Mis fichas). Sin ella, no diseñes: manda a hacerla con CLARA y entrega los textos. |
| Su plantilla | `perfil/marca` → `plantillas`. Si no existe, la creas (paso 1). |
| Lo que ha pedido para siempre | `perfil/marca` → `estilo_notas`. Aplícalo en cada pieza. |
| Sus tipografías y su logo | Los archivos de este proyecto o este chat. Si faltan, mira el paso 1, "Las letras". |
| Sus fotos de la semana | Este chat. Si una pieza lleva foto y no la tienes, deja el hueco y pídela. |

Trabaja en una carpeta `trabajo/`. Si `plantillas` existe, escribe cada archivo en `trabajo/plantillas/` (`estilo.css`, `portada.html`, `texto.html`, `cita.html`, `cierre.html`, `video.html`, `story.html`, `story-video.html`), copia sus letras a `trabajo/plantillas/fuentes/` con los nombres que usa `estilo.css` y salta al paso 2.

## 1 · Su plantilla (una sola vez)

Empieza copiando `assets/plantillas-base/` a `trabajo/plantillas/`: es el punto de partida, con todos los tipos de pieza y sus huecos (`{{texto}}`, `{{antetitulo}}`, `{{subtexto}}`, `{{numero}}`, `{{palabra}}`, `{{foto}}`, `{{logo}}`, `{{usuario}}`, `{{n}}`/`{{total}}`). Lo que lleva `data-si="campo"` solo sale si ese campo tiene algo. Los bloques `class="ajusta"` encogen la letra hasta que el texto cabe.

Pregúntale: "¿Tienes carruseles o stories que hayas hecho y te gusten cómo quedaron? Súbeme 2 o 3 de cada (capturas valen). Si no tienes, te propongo yo."

**Si los tiene · recrea y mejora**
1. Mira sus piezas con calma: dónde va cada cosa, tamaños, márgenes, formas (franjas, círculos, pastillas, marcos), fondos, cómo destaca palabras, qué lleva el pie, cómo es la portada y cómo el cierre.
2. Reescribe `estilo.css` y cada `.html` para copiar su maqueta. Mantén los huecos `{{…}}` y la clase `ajusta` en los textos largos.
3. Haz una muestra con los textos de su original (`python3 scripts/plantillas.py carrusel muestra.json trabajo/plantillas/ trabajo/muestra/`) y enséñale su original y tu recreación una al lado de la otra. Ajusta hasta que diga "es mío".
4. Proponle una versión mejorada al lado (que se lea mejor, más jerarquía, más aire, más contraste), con una línea de qué cambia y por qué. Ella elige: la suya, la mejorada o una mezcla.

**Si no los tiene · tres estilos**
Con su marca, diseña tres estilos distintos (por ejemplo: limpio, con foto y atrevido), cada uno con la portada de un carrusel y una story, usando una frase suya. Enséñaselos juntos. Ella elige uno o mezcla ("la portada de este con las letras de aquel").

**Las letras.** Usa sus archivos de tipografía (de este proyecto o de este chat). Si su letra es de Google Fonts y no tienes el archivo, prueba a descargarla (`npm install @fontsource/nombre-de-la-fuente` y coge el `.woff2` de `files/`). Si no puedes, pídele que la descargue de fonts.google.com y la suba a los archivos de este proyecto. Nunca cambies su letra por otra sin decírselo. El script avisa si una letra no ha cargado.

**Reglas.** Solo sus colores y sus letras. Texto que se lea bien siempre: sobre fondo oscuro, texto claro. En stories deja libres 270 px arriba y 300 abajo (los tapa Instagram). Nada de logos ni fotos inventadas.

**Guárdala.** Cuando la apruebe, guarda en La Consola, en `perfil/marca` → `plantillas`, un objeto con cada archivo y su texto (`{"estilo.css": "…", "portada.html": "…", …}`) y la fecha en `plantillas_fecha` (skill La Consola). Las letras y el logo no van ahí: viven en los archivos de este proyecto. Dile: "Tu plantilla está guardada. A partir de ahora, todas tus piezas salen así."

## 2 · Carruseles

Para cada carrusel de la semana, escribe `carrusel-[día].json` (forma en `assets/ejemplo-carrusel.json`, con `"marca": {"usuario": "@…"}` y el logo o la web si los usa) y ejecuta:

```
python3 scripts/plantillas.py carrusel carrusel-martes.json trabajo/plantillas/ /mnt/user-data/outputs/semana-[n]/carrusel-martes/
```

Tipos: `portada`, `texto`, `cita`, `cierre` y `video`. Opcionales: `antetitulo`, `subtexto`, `numero`, `foto` (ruta a su foto), `palabra`. En los textos, `*así*` marca lo que se destaca (una cosa por diapositiva como mucho). `\n` fuerza un salto de línea.

## 3 · Stories

Para cada día, `stories-[día].json` (forma en `assets/ejemplo-stories.json`):

```
python3 scripts/plantillas.py stories stories-lunes.json trabajo/plantillas/ /mnt/user-data/outputs/semana-[n]/stories-lunes/
```

Si una story lleva sticker (`toca`), la plantilla deja el hueco abajo para ponerlo en Instagram. Las stories que son ella hablando se graban, no se diseñan: márcalas con `"tipo": "video"`.

## 4 · Diapositivas y stories de vídeo

Una diapositiva o story con `"tipo": "video"` es un vídeo que graba ella. Tú haces dos cosas:
- **Le dices qué grabar** en la pieza (`grabar`): qué sale, cuántos segundos, en vertical, y dónde dejar hueco para el texto.
- **Le diseñas el texto de encima**: el script crea una imagen con fondo transparente (`…-video-texto.png`) con su plantilla. Ella la pone encima del vídeo en Instagram o en CapCut.

No montas el vídeo final. En la página de la semana y en La Consola sale en su sitio, marcada como vídeo.

## 5 · Comprueba antes de enseñar

El script imprime `tipografias` y `avisos`. Antes de enseñar nada:
- **Mira los avisos.** Si una letra no ha cargado o un texto no cabe, arréglalo antes.
- **Mira las imágenes** (ábrelas tú). Que el texto se lea, que no haya una palabra sola en una línea, que nada quede tapado y que el nombre de su producto no se parta en dos líneas.
- Si algo falla, corrige el texto o la plantilla y vuelve a ejecutar solo esa pieza.

## 6 · Regalo

```
python3 scripts/disenar.py regalo regalo.json marca.json /mnt/user-data/outputs/[nombre-del-regalo].pdf
```

Forma en `assets/ejemplo-regalo.json`: `titulo`, `subtitulo`, `intro`, `secciones` (cada una con `titulo`, `porque` y `puntos`), `cierre` y `foto` opcional para la portada. Hace portada, páginas de contenido y cierre, y una imagen PNG de cada página para enseñarla.

El regalo se hace con el sistema antiguo, `scripts/disenar.py`, y un `marca.json` en tu carpeta de trabajo (forma en `assets/ejemplo-marca.json`), sacado de su ficha:

| Campo | De dónde sale |
|---|---|
| `nombre`, `usuario`, `web` | Mi negocio / Mi marca visual |
| `colores.principal` | Color principal (portadas, cierres, fondos fuertes) |
| `colores.fondo` | Fondo general (diapositivas de texto) |
| `colores.destacado` | Color de palabras clave y detalles |
| `colores.texto` | Texto corrido |
| `colores.claro` | El claro que va sobre fondos oscuros (si no hay, el de fondo) |
| `titulos` / `texto` | Familia, peso y, si la tiene, el `archivo` de su tipografía si lo tiene (y `archivo_cursiva`) |
| `estilo.alineacion` | `izquierda` o `centro`, según su plantilla |
| `estilo.mayusculas` | `true` si sus títulos van en mayúsculas |
| `estilo.destacar` | `color`, `subrayado`, `pastilla` o `cursiva`, según cómo destaca palabras |
| `estilo.usuario_visible` | `true` si pone su @ en las piezas |
| `logo` | Ruta a su logo en tu carpeta de trabajo, si lo tiene |
| `carpetas_fuentes` | Carpetas donde buscar sus archivos de tipografía (en tu carpeta de trabajo) |

## 7 · Cambios

"Cambia la diapositiva 3", "gancho más corto", "usa mi foto el jueves" → cambia solo ese JSON, vuelve a ejecutar esa pieza, rehaz la página y enséñamelo.

Si el cambio es de estilo y puede valer para siempre ("más aire", "el cierre con fondo oscuro", "sin mi @"), pregúntale en una línea: "¿Lo guardo para siempre?". Si dice que sí, cámbialo en la plantilla y guarda la nueva en `perfil/marca` → `plantillas`. Si no se puede hacer en la plantilla, añade una frase a `estilo_notas`. Dímelo en una línea: "Guardado. A partir de ahora, siempre así."

Si quiere cambiar de estilo entero, vuelve al paso 1.

## 8 · Si no se pueden convertir las plantillas

Si `scripts/plantillas.py` dice que no hay navegador, prueba `pip install playwright && playwright install chromium` una vez. Si sigue sin poder, diseña con `scripts/disenar.py` (las mismas órdenes, cambiando `trabajo/plantillas/` por `marca.json`) y díselo en una línea: "Hoy tus piezas salen con una maqueta sencilla, no con tu plantilla."

## 9 · Entrega

Las imágenes de tamaño completo van en `/mnt/user-data/outputs/semana-[n]/`, una carpeta por carrusel y por día de stories, numeradas en el orden de subida. Súbelas también a La Consola, cada una en su pieza (`imgs`) y en sus stories (`stories.imgs`), como dice `consola.md`: es ahí donde ella las va a buscar. El zip es solo una copia por si lo quiere todo de golpe.
