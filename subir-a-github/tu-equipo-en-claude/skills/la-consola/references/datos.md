# Qué se guarda en La Consola

Fechas siempre en formato `AAAA-MM-DD`. Textos en castellano, con la voz de la clienta cuando son suyos. Documentos: `colección/id`.

## Lo que escribe Marco

### `marco_dias/AAAA-MM-DD` · un documento por día con contenido
```json
{
  "fecha": "2026-12-03",
  "dia": "Jue 3 · Carrusel",
  "stories": {
    "idea": "Detrás de cámaras: la clienta que no quería salir en fotos",
    "forma": "Conversación",
    "palabra": "FOTOS",
    "nota": "súbelas todas juntas a las 9:30 y déjalas caducar",
    "items": [ { "ensena": "qué se ve en la story", "texto": "texto que va encima", "toca": "Encuesta: Sí / No" } ],
    "imgs": [ "/_blob/…", "/_blob/…" ]
  },
  "piezas": [ {
    "tipo": "Carrusel" ,
    "gancho": "…",
    "pilar": "uno de sus pilares, como está en Mi negocio",
    "escalon": 2,
    "grabar": "qué grabar o cómo se hace",
    "formato": "9 diapositivas · su estilo",
    "slides": [ "texto de cada diapositiva" ],
    "guion": "solo en reels hablados",
    "rapida": "la versión de 5 segundos",
    "imgs": [ "/_blob/…" ],
    "caption": "…",
    "palabra": "PALABRA"
  } ]
}
```
- `tipo`: "Reel", "Reel · hablando", "Carrusel", "Post"…
- `escalon`: el número del escalón del camino de su clienta (Mi negocio) que trabaja la pieza.
- `stories`: en la reunión semanal Marco guarda solo `idea`, `forma` y `palabra` (sin `items`). La Consola enseña "Hoy toca" con un botón que copia "Marco, hazme las stories del…". Cuando las hace ese día, añade `items` e `imgs` y conserva lo demás.
- No escribas `nota`, `editado` ni `res`: son de la clienta. Si el documento ya existe, conserva esos campos.

### `marco_prep/ID` · lo que hay que preparar
```json
{ "orden": 1, "grupo": "pasos", "titulo": "Programar los emails", "detalle": "…", "cuando": "2026-12-01", "urgente": false, "done": false }
```
- `grupo`: "pasos" (cosas que dejar listas) o "guiones" (lo que hay que grabar esta semana).
- `cuando`: la fecha límite. Si es para hoy, la fecha de hoy. Sin fecha: "".
- Nunca cambies `done` de algo que ella ya ha marcado.

### `marco_emails/ID`
```json
{ "orden": 3, "titulo": "3. Lo que abro el miércoles", "cuando": "Mar 1 dic · 9:00 · a toda tu lista", "fecha": "2026-12-01", "asunto": "…", "cuerpo": "…", "auto": false, "programado": false }
```
- `auto: true` si sale solo (bienvenida de una secuencia). No toques `programado` si ya está en true.

### `marco/semana`
```json
{ "semana": 3, "inicio": "2026-11-30", "fin": "2026-12-06", "para_que": "Lista de espera · comentan LISTA", "dia_grabar": "lunes por la mañana", "stories_linea": "Lun encuestas · Mar detrás de cámaras · …" }
```

### `marco/mes`
```json
{
  "inicio": "2026-12-01", "fin": "2026-12-31",
  "objetivo": "una frase con el objetivo y las fechas clave",
  "ventas_obj": [5, 10, 20],
  "tipo": "Lanzamiento",
  "fases": [ { "desde": "2026-12-01", "hasta": "2026-12-08", "c": "l" } ],
  "hitos": [ { "fecha": "2026-12-09", "lado": "up", "txt": "Abre el carrito", "sub": "mié 9 · 9:00" } ],
  "leyenda": [ { "c": "l", "txt": "Lista de espera" } ],
  "fijos": [ { "titulo": "Palabra de todos los posts", "texto": "…" } ]
}
```
- Colores de `c`: `l` lila (lista de espera o captar), `p` rayado (puente o pausa), `c` rojo (carrito abierto o venta), `d` gris (después), `n` beige (contenido normal). Pon en `leyenda` el nombre de cada fase como lo diría ella.
- `hitos`: los momentos clave del mes (como mucho 5). Alterna `lado` "up" y "dn" para que no se pisen.
- `ventas_obj`: mínimo, medio y super del objetivo. En meses sin venta, quítalo.

### `marco_ano/AAAA-MM` · el año, un documento por mes
```json
{ "tipo": "soft", "semanas": ["regalo","regalo","lista","carrito"], "nota": "Taller de marca", "quien": "marco" }
```
- `tipo`: "soft" (soft launch), "largo" (lanzamiento largo), "captar", "servicios", "contenido", "sembrar" o "" (sin planificar).
- `semanas`: cuatro, una por semana del mes. Cada una: "regalo", "lista", "carrito", "sesion", "contenido", "suave" (sembrar o descanso) o "".
- Un lanzamiento largo ocupa varios meses seguidos: por ejemplo, un mes `largo` con cuatro "regalo" y el siguiente `largo` con "lista", "lista", "lista", "carrito".
- `nota`: qué lanza o qué toca ese mes, en pocas palabras.
- `quien`: "marco" si lo escribe Marco. Si ella lo cambia desde La Consola pasa a "yo": entonces no lo sobrescribas sin preguntarle.

### `ideas/ID` · el banco de ideas
Lo llena ella con el botón de la bombilla. En la reunión semanal, léelo, dile qué ideas encajan este mes y, si usas una, ponle `estado: "usada"` y `marco: "la usé el jueves 3"`. No borres ideas.

### `resultados/lanzamiento` y `resultados/semanas`
```json
{ "ventas": 3, "lista": 46 }
{ "items": [ { "inicio": "2026-11-30", "fin": "2026-12-06", "seguidoras": 1240, "apuntadas": 46, "ventas": 0 } ] }
```
Cuando en la reunión semanal te dé sus números, apúntalos aquí. Los números de cada pieza van en la pieza: `res: { "vis": 1200, "com": 14, "gua": 30, "seg": 5 }` (visualizaciones, comentarios con la palabra, guardados, seguidores nuevos). Solo números que ella te dé o que salgan de sus conectores. Nunca inventes.

### `resultados/lista` y la meta del mes · cómo va la lista
La meta va en `marco/mes` → `meta`; los números de cada día, en `resultados/lista`:
```json
"meta": { "campo": "lista", "minimo": 200, "objetivo": 350, "wow": 500, "fecha": "2026-12-31", "unidad": "en la lista" }
{ "items": [ { "fecha": "2026-12-04", "total": 30 } ] }
```
- Sale en Hoy, dentro de «Tu mes»: el total, la barra hasta la meta, cuántas lleva esta semana, cuántas le faltan al día y un campo para actualizar el número.
- Cuando ella guarda un número, se apunta la fila de hoy en `resultados/lista` y también `resultados/lanzamiento` → `lista`.
- Si te dice el número en el chat, añade o cambia la fila de hoy (una por día, sin borrar las anteriores) y pon el mismo número en `resultados/lanzamiento` → `lista`.
- Si el objetivo del mes no es la lista, no pongas `meta` con `campo: "lista"`.

### `resultados/serie` · visualizaciones día a día
```json
{ "items": [ { "fecha": "2026-12-03", "vistas": 7602, "alcance": 5284 } ] }
```
- La rellena CLARA cada mañana con el día anterior (últimos 90 días). Resultados pinta las barras de los últimos 30 días y compara los últimos 7 con los 7 anteriores.

### `resultados/informes` · el informe de cada semana (lo escribe Marco)
```json
{ "items": [ { "semana": "23 – 29 nov", "fecha": "2026-11-30", "titular": "Los reels con escena real doblan tu alcance", "nota": "5 piezas, comparadas con tu base de 10 semanas. Datos de Instagram.",
  "arriba": [ { "txt": "3.200 vistas, el doble de tu base", "tipo": "sólido", "pieza": { "fecha": "2026-11-24", "tipo": "Reel", "gancho": "«Empiezas la mañana mirando el correo…»", "url": "https://www.instagram.com/reel/…" } } ],
  "abajo": [ { "txt": "...", "tipo": "pista" } ], "comun": [ ... ], "mas": [ ... ], "dejar": [ ... ],
  "experimentos": [ { "txt": "Gancho con escena en el reel del jueves", "meta": "Más de 2.000 vistas" } ],
  "piezas": [ { "fecha": "2026-11-23", "tipo": "Reel", "gancho": "Cómo conseguir que Claude te conozca", "url": "https://www.instagram.com/reel/…", "veces": "×11,7", "alcance": 2169, "vis": 2644, "gua": 78, "comp": 12, "com": 80 } ] } ] }
```
- `piezas`: todas las publicaciones de la semana con sus números (solo los que den sus conectores; lo que no haya, sin poner). Con ellas se llena sola la sección «Qué piezas funcionan» de Resultados.
- Añade el informe nuevo al principio y guarda los 8 últimos. La pestaña Resultados enseña el último arriba del todo.
- `tipo`: "sólido" (con cuántas piezas detrás, dentro del texto) o "pista". Solo números que salgan de sus conectores o de sus capturas.
- Si el informe trae números de piezas, apúntalos también en el `res` de cada pieza y la fila de la semana en `resultados/semanas` (seguidoras).

## Lo que escribe CLARA

### `clara/dia-AAAA-MM-DD` · su mañana («antes del café»)
```json
{
  "frase": "una frase para el día, con su voz",
  "foco": [ "LA prioridad", "la segunda", "la tercera" ],
  "correo": { "importantes": [ { "txt": "Contestar a Ana", "sub": "pregunta por el precio" } ], "borradores": 2 },
  "agenda": [ { "hora": "10:00", "titulo": "Llamada con Ana", "con": "Ana" } ],
  "hecho": "08:41"
}
```
- `correo.importantes`: solo lo que pide hacer algo. Si no hay nada, déjalo vacío (`[]`): La Consola ya dice «Nada urgente en el correo». Nunca pongas «Nada que contestar» como si fuera una tarea.
- `hecho`: la hora a la que lo has guardado. La Consola la enseña debajo de cada bloque («De tu mañana con CLARA · 8:41»).

## Lo que lee cualquiera

- `marco_estado/checks`: lo que ella ha marcado. `dia-AAAA-MM-DD: true` = publicó ese día. `st-AAAA-MM-DD-n: true` = subió la story n. `pz-AAAA-MM-DD-n: true` = publicó la pieza n de ese día (empieza en 0). Un día cuenta como publicado si tiene `dia-…` o si todas sus piezas tienen `pz-…`. Ella puede mover piezas de un día a otro desde la Consola: lee siempre `marco_dias` antes de dar por hecho en qué día está cada pieza.
- `resultados/negocio`: los números de su negocio que elige ver en «Cómo vas». Cada uno es `{ "v": número, "fecha": "AAAA-MM-DD", "fuente": "a mano" | "CLARA" | "Marco" }` con estas claves: `ventas_mes`, `ventas_24h`, `ingresos_mes` (en euros), `clientas_mes`, `suscriptoras_mes`. Si te dice un número («este mes llevo 3 ventas»), guárdalo aquí con la fecha de hoy y tu nombre en `fuente`, sin borrar los demás. Nunca te inventes un número.
- `ajustes/main` → `numeros`: los números que ha elegido para «Cómo vas» (hasta 4, en orden). Claves posibles: `alcance`, `seguidoras`, `visitas`, `clics`, `vistas` (de Instagram) y `ventas_mes`, `ventas_24h`, `ingresos_mes`, `clientas_mes`, `suscriptoras_mes`, `lista` (de su negocio). Lo cambia ella desde La Consola; no lo toques salvo que te lo pida.
- `resultados/diario`: los números de Instagram de los últimos 7 días, que CLARA actualiza cada mañana (`fecha`, `inicio`, `fin`, `alcance`, `seguidoras`, `visitas`, `clics` y `antes` con los mismos números de los 7 días anteriores). «Cómo vas» los usa cuando son más recientes que la última fila de `resultados/semanas`.
- En `marco_prep`, el `detalle` se ve al tocar «Ver qué hacer». Si es largo, sale el botón Copiar. Si empieza con una línea acabada en dos puntos y una línea en blanco, Copiar copia solo lo que va después.
- `marco_prep` también recibe las tareas que ella apunta desde la bombilla (con `tuya: true` y, si la puso, `cuando`).
- `tareas/ID`: sus tareas `{ texto, creada, hecha }`. `hecha` es la fecha en que la marcó o null.

## Perfil y ajustes

### `ajustes/main`
```json
{ "nombre": "Gema", "marca": "Nombre de su negocio", "marco_url": "https://claude.ai/project/…", "versiones": { "clara": "1.0.0", "marco": "1.0.0", "la-consola": "1.0.0" }, "novedades_mirado": "2026-11-29", "aviso_semanal": "domingo 19:00", "aviso_mensual": "día 1" }
```
`marco_url` lo pega ella si quiere (es opcional). No lo cambies. `afinar_preguntado` (fecha) y `afinar_no` (número) los usa CLARA para preguntar una vez por semana si quiere completar sus fichas en profundidad. `versiones` y `novedades_mirado` los usan CLARA y Marco para avisar de novedades. Al instalar La Consola, apunta en `versiones` la versión 1.0.0 de todas las skills del curso que tenga.

### `perfil/negocio`, `perfil/energia`, `perfil/voz`, `perfil/contenido`, `perfil/marca`
```json
{ "actualizada": "28 nov 2026", "ficha": "la ficha entera, tal cual (markdown)", "secciones": [ { "titulo": "Qué vendo", "md": "texto" } ] }
```
Estados: `"a medias"` si se paró a mitad, `"exprés"` si se hizo la versión rápida y `"completa"` cuando está hecha a fondo. En los dos primeros, añade `"falta": "lo que queda"`.

`ficha` es lo que leen CLARA y Marco: la ficha completa, sin resumir. `secciones` es lo que ve ella en su perfil. `perfil/contenido` no lleva `ficha` (está dentro de la de negocio).

El texto `md` admite: párrafos, `**negrita**`, listas con `- `, tablas con `|`, citas con `> ` y etiquetas sueltas (una línea con palabras separadas por comas). Una línea que empieza por `**Etiqueta:**` se ve como tarjeta.

- **negocio** (de Mi negocio): Quién soy · Qué vendo (tabla) · A quién sirvo · Cómo me posiciono · Mis límites · Adónde voy.
- **energia** (de Cómo funciono): Mis patrones · Cómo funciono (tabla: cómo decido, qué me da energía, qué me agota, cómo trabajo, creo contenido, vendo, cuento lo que hago, lanzo y descanso) · Mis talentos y mis retos · Las estrategias que mejor me encajan · Mis trampas. Es un resumen corto que mezcla la entrevista y las lecturas, sin nombrar datos astrológicos. Nunca escribas aquí su fecha ni su hora de nacimiento.

- **Lecturas, dentro de energia** (opcional): si hizo su carta astral o su diseño humano, añade al final de `secciones` cada lectura entera, con sus cuatro bloques como secciones y el nombre delante: "Carta astral · Tus talentos naturales", "Carta astral · Lo que te reta", "Carta astral · Cómo decides, trabajas, vendes y descansas", "Carta astral · Las mejores estrategias para tu negocio", y lo mismo con "Diseño humano · …". Las tablas tal cual se las contaste. Van solo en `secciones`, para que ella las vea: en `ficha` solo va el resumen. Al añadir una lectura, conserva la otra si ya está.

- **voz** (de Mi voz): Mi voz en una frase · Lo que quiero y lo que no · Movimientos de firma · Ritmo · Palabras mías (etiquetas) · Nunca diría (etiquetas) · Texto de referencia (cita).
- **marca** (de Mi marca visual): Colores (tabla con código) · Tipografías · Estilo · Logo. Además, Marco guarda aquí `plantillas` (su plantilla de diseño: un objeto con cada archivo y su texto), `plantillas_fecha`, `carrusel_look` (su lookbook de carruseles, en texto con sus apartados), `stories_look` (su look de stories) y `estilo_notas` (lista de frases: lo que ella ha pedido para siempre). La Consola los enseña en Mi marca visual. No toques esos campos al actualizar la ficha.
- **contenido** (de Mi negocio, Mi contenido): Mis pilares (tabla) · El camino de mi clienta (tabla de escalones) · Cómo creo · Lo que funciona.

### `resultados/portadas` · las portadas de las piezas (las guarda Marco con el informe)
```json
{ "items": { "DgGEde3xOep": "data:image/jpeg;base64,…" } }
```
- La clave es el código final del enlace de Instagram (`instagram.com/reel/CÓDIGO/`). El valor, una miniatura JPEG muy pequeña (96 px de ancho, unos 3 KB) en `data:image/jpeg;base64,`. La Consola no puede cargar fotos de fuera, por eso van dentro.
- Añade las nuevas sin borrar las anteriores. Si pasan de 60, quita las más antiguas.

### `resultados/semanas` · los números de cada semana
```json
{ "items": [ { "inicio": "2026-11-23", "fin": "2026-11-29", "alcance": 4645, "interacciones": 363, "visitas": 200, "clics": 6, "seguidoras": 81, "apuntadas": 12, "ventas": 1 } ] }
```
- Los de Instagram los apunta Marco con el informe del lunes; apuntadas y ventas, en la reunión semanal. «Cómo vas» enseña la última semana con números y la compara con la anterior.
