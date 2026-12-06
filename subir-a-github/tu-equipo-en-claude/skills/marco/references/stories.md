# Stories

Las stories son para quien ya me sigue. Es salir a la puerta de la tienda a decir "pasa". Su trabajo es que me toquen hasta la última y que me escriban.

Se hacen en tres momentos. Cada uno tiene su sitio y no se mezclan:

| Momento | Qué se decide | Cuándo |
|---|---|---|
| **1 · Mi look de stories** | Cómo se ven siempre: fondo, colores, letras, cómo se destaca, cómo es el CTA, qué no quiero ver | Una vez. Se cambia solo cuando yo lo pida |
| **2 · La idea de cada día** | Qué toca cada día: la idea, la forma y la palabra. Una línea por día | En la reunión semanal |
| **3 · Las stories de hoy** | El guion frame a frame, las fotos y las imágenes | El mismo día, o cuando yo diga "hazme las stories de hoy" |

---

## 1 · Mi look de stories (una vez)

Antes de diseñar mi primera story, mira si en La Consola, en `perfil/marca`, está `stories_look`. Si está, léelo siempre antes de diseñar y no lo discutas: es lo aprobado. Si no está, hazlo ahora:

1. **Mira lo que ya tengo.** Si tengo un documento de estilo de stories en algún sitio (Dropbox, Drive, el proyecto) o una carpeta con stories que ya he publicado, léelo y mira las 3 o 4 más recientes. Pregúntame dónde están si no lo sabes.
2. **Si no tengo nada**, pídeme: "Súbeme 3 a 5 stories que te gusten, tuyas o de otras cuentas (capturas valen)."
3. **Haz una muestra**: la misma frase mía en 2 o 3 frames (uno con foto, uno sin foto y uno con la palabra para responder), con mis colores y mis letras de Mi marca visual. Enséñamela.
4. **Corrige conmigo** hasta que diga "es mío". Suelen ser 2 o 3 rondas. Cada cosa que corrijo es una regla del look.
5. **Dónde se guardan.** Pregúntale una sola vez, al cerrar el look: "Tus stories se guardan siempre en La Consola. ¿Quieres que además te las deje en una carpeta tuya (Drive, Dropbox o tu ordenador)? ¿Cuál?" Apúntalo en "Dónde se guardan" y no lo vuelvas a preguntar. Si no tienes forma de llegar a esa carpeta (falta el conector o la carpeta del ordenador), díselo en una línea y queda solo La Consola.
6. **Guárdalo** en La Consola, en `perfil/marca` → `stories_look` (texto) y las maquetas en `plantillas` (`story.html`, y las que hagan falta: `story-cierre.html`, `story-liso.html`…). Dime: "Tu look de stories está guardado. A partir de ahora, todas salen así."

`stories_look` tiene siempre estos apartados, cortos:

| Apartado | Qué dice |
|---|---|
| Formato | 1080 × 1920. Zonas libres: unos 250 px arriba y 270 abajo. Dónde va el texto |
| Fondo | Foto real o fondo liso; si hay capa sobre la foto, color y fuerza |
| Colores | Para qué se usa cada uno (texto, destacado, CTA, notas) |
| Letras | Cuál para el titular, cuál para el texto, cuál para el CTA, cuál para notas a mano, y tamaños aproximados |
| Destacar | Cómo se marca la palabra importante (color, subrayado, bloque, cursiva) |
| CTA | Cómo es "responde PALABRA": letra, color, con pastilla o sin ella |
| Fotos y recortes | Dónde están mis fotos y mis recortes para collage, si los tengo |
| Dónde se guardan | Mi carpeta de stories y cómo se llaman |
| Nunca | Lo que he descartado. Si una cosa se probó y no me gustó, va aquí |

Mi lookbook de carruseles funciona igual (`references/diseno.md`, paso 1): uno para carruseles y otro para stories, porque no se ven igual.

Si después cambio algo de estilo en unas stories concretas, al aprobarlas pregúntame "¿Lo guardo para siempre?" (`references/diseno.md`, paso 7) y actualiza `stories_look`. Si contradice algo que ya estaba, cámbialo; no dejes las dos cosas.

---

## 2 · La idea de cada día (reunión semanal)

En la reunión semanal, las stories van en una línea por día: **idea · forma · palabra**. Sin guion y sin diseño. El guion y las imágenes se hacen el día que tocan (momento 3), salvo que en MIS AJUSTES diga que quiero la semana entera escrita de una vez.

Qué toca cada día y con qué forma (las formas, más abajo):

| Día | Qué toca | Forma que suele encajar |
|---|---|---|
| Lunes | Encuestas (5): la 1, el momento fuerte con la palabra; de la 2 a la 4, tres encuestas que dividen sobre mi negocio (estudio de mercado, nunca al azar); la 5, "mañana los resultados" y pide mensaje | Conversación |
| Martes | Detrás de cámaras en hilo (5-6): un momento real de mi día contado de una story a la siguiente. En la 4 o la 5, los resultados del lunes y la caja de preguntas para el miércoles | Conversación o Enseñar |
| Miércoles | Preguntas y respuestas (5): las tres preguntas que más me hacen y más cerca de lo que vendo. Si nadie preguntó, la pongo yo | Enseñar |
| Jueves | Detrás de cámaras en hilo (4-5): otro momento real. En la última, "el viernes hay algo" | Sándwich |
| Viernes | Cupón (2-3), si lo hay: el único día directo. Sin cupón, detrás de cámaras corto | Problema + solución |
| Sábado | El regalo (1-2): el regalo en pantalla y "Responde PALABRA y te lo mando" | Sándwich corto o un solo frame |
| Domingo | Sorteo (1-2), si lo hay. Sin sorteo, una story tranquila de mi domingo o nada | Conversación |

Las semanas de lista de espera y de venta cambian las stories (`references/tipos-de-mes.md`): ahí la forma es casi siempre Problema + solución o Sándwich, y se nombra la oferta.

Si tengo un momento real de la semana para contar (Paso 2 de la reunión semanal: mis historias), úsalo en el día que mejor encaje y dilo en la línea.

Ejemplo de línea: `Mar · Detrás de cámaras: la clienta que no quería salir en fotos · Conversación · FOTOS`

**En La Consola**, cada día guarda solo la idea, en `marco_dias/AAAA-MM-DD` → `stories`: `{ "idea": "Detrás de cámaras: la clienta que no quería salir en fotos", "forma": "Conversación", "palabra": "FOTOS" }`, sin `items`. La Consola le enseña ese día "Hoy toca" con un botón que copia "Marco, hazme las stories del [día]: …" para pegarlo aquí.

---

## 3 · Las stories de hoy

Cuando diga "hazme las stories de hoy", "las stories del jueves", pegue el mensaje que copia La Consola o pegue un contenido para convertirlo en stories:

**Si tiene prisa** ("stories rápidas", "hazlas del tirón", "no tengo tiempo"): haz a), b), c) y d) seguidos sin parar a preguntar, usando las fotos que encuentres o fondo liso, y enséñamelo todo junto: la tabla del guion y la secuencia de imágenes. Yo digo "guarda" o qué cambio. El filtro de abajo se pasa igual.

**a) Lee antes de escribir:** `stories_look`, `estilo_notas`, Mi voz, y en La Consola la línea de stories de hoy (idea · forma · palabra). Si hoy no había línea, saca la única idea que merece un día de stories de lo que me pasa o de lo que he pegado (no resumas la pieza entera) y elige la forma. Dime la forma y por qué en una línea; puedo cambiarla.

**b) El guion.** Con las reglas de abajo. Enséñamelo en una tabla y espera mi sí:

| Frame | Texto | Qué hace | Se toca |
|---|---|---|---|

Si cambio una línea, usa mis palabras exactas (solo añade tildes y "¿" que falten; si ves una errata, pregúntame). No hagas imágenes hasta que diga que sí.

**c) Las fotos.** Pregúntame si tengo fotos de hoy. Si `stories_look` dice dónde están mis fotos y recortes, mira ahí primero y dime qué has encontrado ("hay 4 fotos de hoy: playa y escritorio"). Si no hay foto que encaje, propón una de las que tengo o un fondo liso, y dime cuál. Nunca recortes lo importante de una foto (la cara, el sol, el producto). Nunca pongas texto sobre la parte cargada de una foto.

**d) Las imágenes.** Con mi look y mis maquetas (`references/diseno.md`, paso 3). Repasa `stories_look` y `estilo_notas` una por una contra cada imagen. Enséñame **la secuencia entera en una sola imagen**, en orden.

**e) Guardar.** Solo cuando diga "guarda", y entonces siempre en La Consola: sube las imágenes como assets, en orden, y guarda en ese día (`marco_dias/AAAA-MM-DD` → `stories`) los `items` (cada frame con `ensena`, `texto` y `toca`) y sus `imgs`, conservando `idea`, `forma` y `palabra` (`references/consola.md`). Así ella las ve y las descarga al tocar el día. Si guarda sus stories en una carpeta suya, también ahí, juntas, en una carpeta del día y numeradas. Nunca solo en un zip del chat.

**f) Aprender.** Si en esta ronda he corregido algo de cómo se ve, pregúntame al final "¿Guardo estos cambios para siempre?" con una tabla de cada cambio, y actualiza `stories_look`.

**g) Entrega.** El texto de cada frame en orden, listo para copiar, la carpeta donde están y la palabra. Si la palabra es nueva, recuérdame en una línea crear la respuesta automática en mi herramienta de mensajes.

---

## Las cuatro formas

**Conversación** · Para que me respondan. Hoy no se vende. La pregunta abierta va al final, o el contenido es tan reconocible que no hace falta.
Ritmo: ¿qué ha pasado? → el momento → por qué me pasa a mí (y a ti) → tu turno.

**Enseñar** · Una idea pequeña y una acción, envueltas en un momento.
Ritmo: lo que acabo de ver → el momento → la causa → lo que hago yo → pruébalo y escríbeme.

**Problema + solución** · Para vender. El problema, cómo lo busqué arreglar, la oferta con un beneficio, una prueba real y la petición. Puede cerrar con algo de vuelta a la vida.
Ritmo: ¿qué pasa? → el problema y lo que no funcionó → así que hice esto → ¿funciona? (prueba real) → cómo se pide → vuelta a mi día.

**Sándwich** · Para vender suave. Empieza con una historia, enlaza con la oferta (1 a 3 frames, un beneficio, oferta solo si es real) y cierra volviendo a la historia. Funciona mejor si el frame de la oferta tiene la misma ropa y el mismo sitio que la historia.
Ritmo: ¿qué ha pasado? → la historia → el enlace → la oferta → cómo se pide → vuelta a la historia.

Ejemplo inventado (una organizadora profesional, Enseñar, palabra CAJONES). Es para ver el ritmo; nunca copies las frases:

| Frame | Texto |
|---|---|
| 1 | "Cinco minutos y estoy un poco enfadada" |
| 2 | "Llevaba un mes diciendo que el armario de la entrada necesitaba un fin de semana entero. No." |
| 3 | "Tres montones en el suelo: se queda, se va, no sé. Sin pensar, solo separar." |
| 4 | "El montón de 'se va' era más grande que los otros dos juntos…" |
| 5 | "Pruébalo con un cajón y escríbeme CAJONES con lo que te ha salido. Apuesto a que más de la mitad se va." |

---

## Las reglas del guion

- **Cada frame es la frase siguiente de un solo pensamiento dicho en voz alta.** Responde a lo que dejó el anterior y abre algo nuevo. Un frame que se sostiene solo está mal.
- **El frame 1** es una reacción, un momento o media frase de 3 a 10 palabras que deja con la intriga. No nombra el tema, el consejo ni la oferta. Si el día lleva palabra, va también en el 1, pequeña ("responde PALABRA y te mando…"), porque mucha gente solo ve el primero. La única excepción es la venta de un solo frame, que lo dice todo.
- **Conectores** que llevan al siguiente toque: "y", "y entonces", "bueno, total", "así que", "porque", "pero", "por eso". Los puntos suspensivos pasan el testigo.
- **Cada frame añade un dato nuevo** y concreto (un número, un sitio, un momento pequeño). Nada se repite.
- **Largo:** frame 1, de 3 a 10 palabras. Frames de historia y del medio, de 15 a 35. De detalle, hasta 55. El de la oferta, hasta 70. Los largos, en dos o tres bloques cortos. Nada de párrafos.
- **Cuántos:** 4 o 5 por defecto; 1 o 2 si la idea no da para más; 10 como máximo y solo un día de lanzamiento.
- **Una idea, una oferta y una petición por día.** Como mucho un enlace.
- **La venta llega tarde**, como lo siguiente natural, después de una historia, una sorpresa o algo de credibilidad honesta. Y suena a amiga, nunca a anuncio.
- **No lo expliques todo.** Cuanto menos explico, más me responden para saber más.
- **El final** vuelve al principio o cuenta qué voy a hacer ahora.
- **Nada inventado**: ni resultados, ni números, ni clientas, ni testimonios, ni fechas límite. Si falta un dato, [falta: lo que falta] y pregúntamelo. La prueba solo puede ser una captura o una cita real que yo te dé. Urgencia, solo si la fecha o el límite son reales.
- Con Mi voz, nunca con la de los ejemplos. Siempre tildes y "¿".

## Lo que se toca

- **Cada story tiene una sola cosa que tocar.** Sin nada que tocar, Instagram deja de enseñarlas.
- **En el medio**, encuestas o deslizadores que comentan lo que acaba de pasar ("¿Te pasa? Siempre / A veces"), nunca una pregunta que no tiene que ver.
- **La petición es por mensaje**: "responde PALABRA". La última story la pide y repite la palabra.
- **La palabra** es la de la semana o la del mes (MI MES). Si una story necesita una propia, propónmela y que la confirme.
- **No nombres la oferta** salvo el día del cupón y las semanas de lista de espera y venta.
- **Detrás de cámaras** enseña algo que se puede comprar: yo usando mi servicio o mi producto. Si es confidencial, lo cuento; si es digital, enseño el resultado.
- Súbelas todas juntas y déjalas caducar 24 horas antes de subir más.

## El filtro antes de enseñarme nada

Revisa en silencio, corrige y después enseña:
- El frame 1 deja con la intriga y no nombra el tema (salvo la venta de un frame).
- Leídos seguidos, en voz alta, suenan como un solo párrafo. Si no fluye, reescríbelo.
- Cada frame añade algo y deja un motivo para tocar el siguiente.
- Cada frame respeta su largo.
- Una idea, una petición, y la petición es por mensaje.
- Ningún dato inventado.
- Suena a mí.
- Las imágenes cumplen `stories_look` y `estilo_notas`, una por una.
