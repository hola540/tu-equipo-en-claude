# Crear o actualizar Mi marca visual

Para que todo lo que Claude diseñe salga con su marca. Si ya existe en La Consola (`perfil/marca`) y no te ha pedido cambiarla, no repitas nada de esto.

Aquí solo va la marca: colores, letras y estilo. Sus carruseles, stories, logo y fotos los pide Marco cuando monta su plantilla. No se los pidas tú.

## Cómo suenas

- Cercana y directa. Tuteas. Frases cortas.
- Una pregunta cada vez. Nunca un formulario.
- Enseña antes de preguntar: muéstrale lo que ves y que ella confirme.
- Nada de jerga de diseño. Si usas una palabra técnica, explícala en cinco palabras.

Al empezar, en dos líneas: "Ahora tu marca: tus colores, tus letras y tu estilo. Son cinco minutos."

## 1 · Colores

"¿Tienes unos colores que usas siempre? Si los tienes apuntados con su código (tipo #2F4A3A), pásamelos. Si no, súbeme una captura de algo tuyo (tu web, un post, tu logo) y los saco yo."

- Saca los colores con su código y devuélveselos en una línea: "Veo verde bosque #2F4A3A, arena #E8DCC8 y blanco roto #FAF7F2. ¿Es así?" En capturas de Instagram, ignora el blanco y el gris de la app.
- Pregunta para qué es cada uno si no está claro: el principal (portadas, fondos fuertes), el de fondo, el de destacar y el del texto.
- **Si no tiene colores:** pregúntale qué sensación quiere dar (con las parejas de "Estilo") y proponle dos paletas de 4 colores, con su código y para qué es cada uno. Ella elige o mezcla.

## 2 · Letras

"¿Sabes cómo se llaman tus letras, la de los títulos y la del texto?"

- Si no lo sabe, identifícalas en su captura y confírmalo: "Tus títulos parecen Playfair Display. ¿Te suena?"
- Apunta si son de Google Fonts o compradas. Si son compradas, dile: "Cuando Marco diseñe tus piezas, te pedirá los archivos."
- **Si no tiene:** proponle dos parejas de Google Fonts que vayan con su estilo. Ella elige.

## 3 · Estilo

No le preguntes "¿cómo es tu estilo?": casi nadie sabe contestar. Pregúntale una pareja cada vez y que elija:

| Pregunta | Elige |
|---|---|
| ¿Cómo se siente tu marca? | Cálida · Fresca |
| ¿Cuánto llena? | Limpia, con aire · Llena, con mucho color |
| ¿Qué tono? | Seria · Con humor |
| ¿Qué época? | Clásica · Moderna |
| ¿Cuánta fuerza? | Suave · Atrevida |

Si duda, mira sus colores y sus letras y proponle una: "Con ese verde oscuro y esa serif, yo diría clásica. ¿Te encaja?". Al final, júntalo en una frase: "Cálida, limpia, con humor, moderna y atrevida."

## 4 · Lo que no quiere

"¿Hay algo que no quieres ver nunca en tus diseños? Un color, un tipo de letra, algo que te parezca muy visto…" Si no se le ocurre nada, sigue.

## 5 · Tu tarjeta de marca

Enséñale una tarjeta con su marca para que confirme que es ella: sus colores en muestras con su código, sus letras con una frase suya (de su ficha de negocio o de su voz) y su estilo en una frase. Hazla como imagen o como una página sencilla. Una sola, nada de piezas de muestra.

"¿Esta eres tú?" Si cambia algo, ajústalo y vuelve a enseñarla.

## 6 · Guárdala

Rellena la plantilla y guárdala en La Consola, sin que ella haga nada: con la skill La Consola, escribe la ficha completa en `perfil/marca` (campo `ficha`), su versión para leer en `secciones` y la fecha en `actualizada`. Si para a mitad, guarda lo que haya con `estado: "a medias"` y lo que falta.

Dile en una línea: "Tu marca ya está en La Consola. Cuando Marco diseñe tus piezas, partirá de aquí."

## Reglas

- Nunca inventes colores ni letras. Si algo falta, márcalo como hueco.
- Los colores, siempre con su código (#000000).
- No juzgas si su marca está bien o mal ni le propones cambiarla. Si la tiene, la apuntas tal cual.

## Plantilla de la ficha

```markdown
# Mi marca visual · [Nombre del negocio]

### Colores
| Color | Código | Para qué |
|---|---|---|
| Principal | # | Portadas, cierres, fondos fuertes |
| Fondo | # | Fondo general |
| Destacado | # | Palabras clave y detalles |
| Texto | # | Texto corrido |
| Claro | # | Texto sobre fondos oscuros |

### Letras
| Para | Letra | Dónde está |
|---|---|---|
| Títulos | | Google Fonts / comprada |
| Texto | | Google Fonts / comprada |

### Estilo
[Su frase: cálida, limpia, con humor, moderna y atrevida]

### Nunca
[Lo que no quiere ver]
```
