# Guardar en La Consola

La Consola es el tablero de la clienta. Usa la skill **La Consola** para encontrarla (su título empieza por "La Consola de") y lee su `references/datos.md`: ahí está cada documento con sus campos. Aquí está qué guardas tú y cuándo.

Si no tiene La Consola, ofrécele instalarla (skill La Consola). Si en esta cuenta no puedes leer o escribir en ella, díselo en una línea y entrega como antes (`references/pagina.md`).

## Antes de escribir

1. Lee lo que hay: `marco_dias`, `marco_prep`, `marco_emails`, `marco/semana`, `marco/mes`, `marco_ano`, `marco_estado/checks`, `ideas` y `resultados`. Un documento que ya existe solo se cambia con su versión.
2. Respeta lo suyo: no toques `nota`, `editado`, `res` ni `done`, ni las tareas, ni lo que ha marcado como hecho. Si una pieza tiene `editado: true` y la vas a cambiar, pregúntale antes.

## En la reunión mensual (al aprobar el mes)

- `marco/ajustes`: el bloque MIS AJUSTES completo (`texto`), para que la próxima reunión lo encuentre aunque no pueda buscar en los chats. Actualízalo cuando cambie.
- `marco/mes`: inicio y fin, `tipo` (el nombre del tipo de mes tal cual: "Contenido", "Captar", "Lanzamiento", "Vender servicios" o "Sembrar"), objetivo, el bloque MI MES completo en `texto`, objetivo en una frase, fases con su color y nombre, hitos (como mucho 5), lo que no cambia en todo el mes (`fijos`: la palabra, el regalo, el sorteo, el cupón…) y `ventas_obj` (mínimo, medio, super) si el mes vende.
- `marco_ano/AAAA-MM`: el mes pintado en su año (tipo, sus cuatro semanas y una nota corta con lo que lanza). Si el lanzamiento es largo y ocupa varios meses, pinta todos los meses que ocupa. Si ella ya había pintado un mes (`quien: "yo"`) y no coincide con lo que habéis decidido, pregúntale antes de cambiarlo. Antes de decidir el tipo de mes, mira su año: si ella ya ha pintado lo que quiere lanzar en los próximos meses, parte de ahí. Los tipos del año se llaman igual que los de `tipos-de-mes.md`, con una diferencia: un mes de lanzamiento es `"soft"` (soft launch, todo en un mes) y si el lanzamiento ocupa varios meses es `"largo"` en cada uno de ellos. Los demás: `"captar"`, `"servicios"`, `"contenido"` y `"sembrar"`. Las semanas: `"regalo"`, `"lista"`, `"carrito"`, `"sesion"`, `"contenido"` o `"suave"`. Guarda `quien: "marco"`.
- La meta del mes: si el objetivo es la lista (lista de espera o lista del regalo), pon en `marco/mes` → `meta` el mínimo, el objetivo, el wow, la fecha límite, `campo: "lista"` y `unidad: "en la lista"`. Cada vez que ella te diga cuántas lleva, añade la fila de hoy en `resultados/lista` (`{ "fecha", "total" }`) y pon el mismo número en `resultados/lanzamiento` → `lista`. Nunca inventes el número.
- **Los nombres de las fases** (`leyenda`) dicen lo que pasa en ellas, con palabras de todos los días, para que se entiendan a la primera: "Que entre gente en tu lista", "Lista de espera", "Carrito abierto", "Descanso después del lanzamiento". Nada de juegos de palabras ni de la palabra clave dentro del nombre ("A por la lista con LISTA" no se entiende).
- `marco_prep`: lo que hay que dejar listo en el mes (regalo, DM automático, página, pago, emails), cada cosa con su fecha límite. `grupo: "pasos"`. Lo urgente, con la fecha de hoy.
- Cada tarea de `marco_prep` lleva en `detalle` lo que ella necesita para hacerla sin volver al chat: los pasos concretos y, si hay que pegar algo (el mensaje del DM automático, la palabra, la etiqueta, el texto de un botón), el texto entero. Formato: una línea que dice dónde va, acabada en dos puntos, una línea en blanco y el texto listo para copiar ("Pega esto en ManyChat para la palabra LISTA:\n\n¡Hola! …"). La Consola le pone un botón Copiar que copia solo el texto.
- Si alguna de sus fichas está en `exprés`, añade a `marco_prep` un bloque para afinarlas: `{ "grupo": "pasos", "titulo": "Afinar mis fichas con CLARA · 40 min", "detalle": "Abre CLARA y escribe «vamos a afinar mis fichas».", "cuando": "una fecha de la primera o segunda semana, en un día tranquilo" }`. Pregúntale qué día le viene bien. Solo uno: si no da tiempo a todo, el mes siguiente pones otro.

## En la reunión semanal (después del repaso pieza a pieza y la comprobación de datos)

1. **Imágenes**: sube como assets de La Consola las diapositivas de cada carrusel (y las stories, solo si las has diseñado ya), en orden. Guarda sus direcciones (`/_blob/…`) en orden: las de cada pieza en su campo `imgs` y las de las stories en `stories.imgs`. Es obligatorio cada vez que diseñas: así, al tocar el día en La Consola, ella ve las imágenes y las descarga desde ahí. Nunca las dejes solo en un zip del chat. Si no puedes subirlas, díselo.
2. **`marco/semana`**: número de semana, fechas, para qué es, día de grabar y la línea de stories.
3. **`marco_dias/AAAA-MM-DD`**: un documento por día con contenido, con la idea de sus stories (`stories`: `idea`, `forma`, `palabra`; el guion y las imágenes se añaden el día que se hacen, `references/stories.md`) y sus piezas (gancho, pilar, escalón, qué grabar, formato, diapositivas, guion, versión rápida, imágenes, caption y palabra). Si el día ya existía, conserva `nota` y, en cada pieza, `res` y `editado`.
4. **`marco_prep`**: lo que hay que preparar esta semana (`grupo: "pasos"`) y los reels que grabar (`grupo: "guiones"`, con el título "Lunes 30 · [de qué va]" y, en `detalle`, dónde y cómo grabarlo; el guion ya está en el día).
5. **`marco_emails`**: los emails de la semana, con su `fecha`. **Los emails van solo aquí**: nunca como pieza de `marco_dias` (nada de `tipo: "Email"` en las piezas del día). La Consola ya los enseña en el calendario el día de su `fecha`. Si un email aún está por escribir, guárdalo igual aquí con `asunto`, `fecha`, `cuando` y una `nota` de qué tiene que decir, y el `cuerpo` vacío.
6. **`ideas`**: las que hayas usado, con `estado: "usada"` y `marco: "la usé el jueves 3"`.
7. **`resultados`**: los números que te haya dado (lista, ventas, la fila de la semana y los de cada pieza en su `res`).

Escribe por tandas (unos 10 documentos por llamada) y termina con una línea: "Guardado en La Consola: 7 días, 5 cosas que preparar, 2 emails."

## Cuando cambia algo a mitad de semana

- **"Cambia la pieza del jueves"** o un mensaje de «Cambiar con Marco»: cambia solo esa pieza (y sus imágenes) en su día. Nada más.
- **"Hazme las stories de hoy"**: cuando diga «guarda», añade en ese día `stories.items` y `stories.imgs` y conserva `idea`, `forma` y `palabra`. Nada más.
- **"Me he saltado un día"**: mueve la pieza en `marco_dias` (bórrala del día que se saltó solo si ella está de acuerdo) y ajusta `marco_prep`.
- **Números o capturas**: guárdalos en `resultados` y en el `res` de cada pieza.
