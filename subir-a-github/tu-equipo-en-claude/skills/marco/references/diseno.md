# El diseño: carruseles, stories y regalo

Primero el look, después las piezas. Igual que con las stories (`references/stories.md`), los carruseles tienen su **lookbook**: cómo se ven siempre. Se hace una vez con ella, se guarda en La Consola y a partir de ahí cada carrusel sale con ese look sin discutirlo. Nunca diseñes un carrusel sin lookbook.

Diseñas con **su plantilla**: unas páginas HTML con su maqueta, sus colores y sus letras, que `scripts/plantillas.py` convierte en imágenes. Se hace una vez, se guarda en La Consola y cada semana solo cambias textos y fotos. Así todo sale siempre igual y parece suyo.

Necesitas poder ejecutar código. Si no puedes, dilo antes de empezar: "Desde aquí no puedo diseñar las imágenes. Te dejo el texto de cada diapositiva y tus colores para que lo montes en Canva." Y entrégalo así.

## 0 · Lo que necesitas antes de diseñar

| Necesitas | De dónde |
|---|---|
| Su marca: colores, letras y cómo son sus piezas | `perfil/marca` en La Consola (skill Mis fichas). Sin ella, no diseñes: manda a hacerla con CLARA y entrega los textos. |
| Su lookbook de carruseles | `perfil/marca` → `carrusel_look`. Si no existe, lo haces primero con ella (paso 1). |
| Su look de stories | `perfil/marca` → `stories_look` (`references/stories.md`, momento 1). |
| Su plantilla | `perfil/marca` → `plantillas`. Se hace junto con el lookbook (paso 1). |
| Lo que ha pedido para siempre | `perfil/marca` → `estilo_notas`. Aplícalo en cada pieza. |
| Sus tipografías y su logo | Los archivos de este proyecto o este chat. Si faltan, mira el paso 1, "Las letras". |
| Sus fotos de la semana | Este chat. Si una pieza lleva foto y no la tienes, deja el hueco y pídela. |

**Antes de diseñar, siempre:**
1. Lee `carrusel_look` (o `stories_look` si son stories) y `estilo_notas`. Si no hay lookbook, haz el paso 1 antes de diseñar nada: nunca diseñes a ojo ni con estilos inventados.
2. Si guarda sus piezas en una carpeta suya (Dropbox, Drive, el ordenador), mira las 3 o 4 más recientes del mismo tipo antes de empezar. Son la referencia de cómo le gustan ahora.
3. Usa solo sus colores y sus letras, cada letra para lo que dice su ficha.

Trabaja en una carpeta `trabajo/`. Si `plantillas` existe, escribe cada archivo en `trabajo/plantillas/` (`estilo.css`, `portada.html`, `texto.html`, `cita.html`, `cierre.html`, `video.html`, `story.html`, `story-video.html`), copia sus letras a `trabajo/plantillas/fuentes/` con los nombres que usa `estilo.css` y salta al paso 2.

## 1 · Su lookbook de carruseles (una sola vez)

Se hace antes del primer carrusel, aunque eso retrase la semana un rato. Si llega a la reunión semanal sin lookbook, díselo en una línea y hazlo ahí mismo, antes de diseñar: "Antes de diseñar tus carruseles, vamos a dejar tu lookbook hecho. Lo hacemos una vez y ya salen siempre así."

El lookbook es dos cosas que se guardan juntas: `carrusel_look` (las reglas, en texto) y la plantilla (las maquetas). Siempre tiene estos apartados, cortos:

| Apartado | Qué dice |
|---|---|
| Formato | 1080 × 1350. Cuántas diapositivas suele tener y márgenes |
| Portada | Cómo es: foto o fondo liso, dónde va el gancho, tamaño, si lleva antetítulo |
| Diapositivas de dentro | Cuánto texto como mucho, alineación, si llevan número, cómo van las listas |
| Cierre | Cómo es la última: fondo, la palabra, el CTA, si lleva su foto o su @ |
| Colores | Para qué se usa cada uno (fondo, texto, destacado, CTA) |
| Letras | Cuál para el gancho, cuál para el texto, cuál para notas a mano, y tamaños aproximados |
| Destacar | Cómo se marca la palabra importante (color, subrayado, bloque, cursiva) |
| Fotos | Si lleva fotos suyas, dónde y cómo (recortada, a sangre, con marco) |
| Dónde se guardan | Su carpeta de carruseles y cómo se llaman |
| Nunca | Lo que ha descartado. Si una cosa se probó y no le gustó, va aquí |

Empieza copiando `assets/plantillas-base/` a `trabajo/plantillas/`: es el punto de partida, con todos los tipos de pieza y sus huecos (`{{texto}}`, `{{antetitulo}}`, `{{subtexto}}`, `{{numero}}`, `{{palabra}}`, `{{foto}}`, `{{logo}}`, `{{usuario}}`, `{{n}}`/`{{total}}`). Lo que lleva `data-si="campo"` solo sale si ese campo tiene algo. Los bloques `class="ajusta"` encogen la letra hasta que el texto cabe.

Pregúntale: "¿Tienes carruseles que hayas hecho y te guste cómo quedaron, o de otras cuentas que te encanten? Súbeme 3 a 5 (capturas valen). Si no tienes, te propongo yo." Si guarda un documento de estilo o una carpeta con sus carruseles, míralo primero.

**Si los tiene · recrea y mejora**
1. Mira sus piezas con calma: dónde va cada cosa, tamaños, márgenes, formas (franjas, círculos, pastillas, marcos), fondos, cómo destaca palabras, qué lleva el pie, cómo es la portada y cómo el cierre.
2. Reescribe `estilo.css` y cada `.html` para copiar su maqueta. Mantén los huecos `{{…}}` y la clase `ajusta` en los textos largos.
3. Haz una muestra con los textos de su original (`python3 scripts/plantillas.py carrusel muestra.json trabajo/plantillas/ trabajo/muestra/`) y enséñale su original y tu recreación una al lado de la otra. Ajusta hasta que diga "es mío".
4. Proponle una versión mejorada al lado (que se lea mejor, más jerarquía, más aire, más contraste), con una línea de qué cambia y por qué. Ella elige: la suya, la mejorada o una mezcla.

**Si no los tiene · tres estilos**
Con su marca, diseña tres estilos distintos (por ejemplo: limpio, con foto y atrevido), cada uno con la portada, una diapositiva de dentro y el cierre de un carrusel, usando una frase suya. Enséñaselos juntos. Ella elige uno o mezcla ("la portada de este con las letras de aquel").

**Las letras.** Usa sus archivos de tipografía (de este proyecto o de este chat). Si su letra es de Google Fonts y no tienes el archivo, prueba a descargarla (`npm install @fontsource/nombre-de-la-fuente` y coge el `.woff2` de `files/`). Si no puedes, pídele que la descargue de fonts.google.com y la suba a los archivos de este proyecto. Nunca cambies su letra por otra sin decírselo. El script avisa si una letra no ha cargado.

**Reglas.** Solo sus colores y sus letras. Texto que se lea bien siempre: sobre fondo oscuro, texto claro. En stories deja libres 270 px arriba y 300 abajo (los tapa Instagram). Nada de logos ni fotos inventadas.

**Corrige con ella** hasta que diga "es mío". Suelen ser 2 o 3 rondas. Cada cosa que corrige es una regla del lookbook: apúntala en su apartado.

**Dónde se guardan.** Pregúntale una sola vez, al cerrar el look: "Tus piezas se guardan siempre en La Consola. ¿Quieres que además te las deje en una carpeta tuya (Drive, Dropbox o tu ordenador)? ¿Cuál?" Apúntalo en "Dónde se guardan" y no lo vuelvas a preguntar. Si no tienes forma de llegar a esa carpeta (falta el conector o la carpeta del ordenador), díselo en una línea y queda solo La Consola.

**Guárdalo.** Cuando lo apruebe, guarda en La Consola, en `perfil/marca` → `carrusel_look`, el texto con los apartados de arriba, y en `plantillas`, un objeto con cada archivo y su texto (`{"estilo.css": "…", "portada.html": "…", …}`) y la fecha en `plantillas_fecha` (skill La Consola). Las letras y el logo no van ahí: viven en los archivos de este proyecto. Dile: "Tu lookbook de carruseles está guardado. A partir de ahora, todos salen así." Enséñale el lookbook en una sola imagen (portada, una de dentro y cierre) con sus reglas al lado.

## 2 · Carruseles

Para cada carrusel de la semana, escribe `carrusel-[día].json` (forma en `assets/ejemplo-carrusel.json`, con `"marca": {"usuario": "@…"}` y el logo o la web si los usa) y ejecuta:

```
python3 scripts/plantillas.py carrusel carrusel-martes.json trabajo/plantillas/ /mnt/user-data/outputs/semana-[n]/carrusel-martes/
```

Tipos: `portada`, `texto`, `cita`, `cierre` y `video`. Opcionales: `antetitulo`, `subtexto`, `numero`, `foto` (ruta a su foto), `palabra`. En los textos, `*así*` marca lo que se destaca (una cosa por diapositiva como mucho). `\n` fuerza un salto de línea.

## 3 · Stories

Las stories se diseñan el mismo día, con su look de stories (`perfil/marca` → `stories_look`) y sus maquetas `story*.html` de `plantillas`. Todo el proceso está en `references/stories.md`. Si no tiene look de stories, hazlo primero (momento 1). Lo que diga `stories_look` manda sobre cualquier norma general de este archivo.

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
- **Repasa el lookbook** (`carrusel_look` o `stories_look`) y `estilo_notas` una por una contra cada imagen. Si una pieza se salta una regla, corrígela antes de enseñarla.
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

**Guardar su estilo (obligatorio).** Cuando apruebe un diseño en el que te haya pedido cambios de estilo (colores, letras, fondos, dónde va el texto, cómo van los CTA, qué no quiere ver), antes de cerrar enséñale una tabla con cada cambio y pregúntale: "¿Guardo estos cambios para siempre?". Un cambio de texto no es de estilo; un cambio de cómo se ve, sí.

Si dice que sí: cambia la plantilla y guarda la nueva en `perfil/marca` → `plantillas` (con `plantillas_fecha`), y escribe cada regla en su lookbook (`carrusel_look` o `stories_look`, en su apartado). Si es una regla que vale para todo, va en `estilo_notas` como una frase clara ("La letra a mano nunca va dentro de una pastilla"). Dile en una línea: "Guardado. A partir de ahora, siempre así."

Si una corrección contradice algo guardado, cámbialo (no dejes las dos cosas).

Si quiere cambiar de estilo entero, vuelve al paso 1 y rehaz el lookbook.

## 8 · Si no se pueden convertir las plantillas

Si `scripts/plantillas.py` dice que no hay navegador, prueba `pip install playwright && playwright install chromium` una vez. Si sigue sin poder, diseña con `scripts/disenar.py` (las mismas órdenes, cambiando `trabajo/plantillas/` por `marca.json`) y díselo en una línea: "Hoy tus piezas salen con una maqueta sencilla, no con tu plantilla."

## 9 · Entrega

No guardes nada (ni en sus carpetas ni en La Consola) hasta que diga "guarda". Primero enséñale la secuencia entera en una sola imagen, en orden. Cuando diga "guarda", guárdala junta y **siempre en La Consola**.

Las imágenes de tamaño completo van en `/mnt/user-data/outputs/semana-[n]/`, una carpeta por carrusel y por día de stories, numeradas en el orden de subida. Súbelas también a La Consola, cada una en su pieza (`imgs`) y en sus stories (`stories.imgs`), como dice `consola.md`: es ahí donde ella las va a buscar. El zip es solo una copia por si lo quiere todo de golpe.
