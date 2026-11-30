# La página Tu semana · Claridad con Claude

La página es lo que vive en su móvil toda la semana. El plan del chat es el detalle; la página es la entrega. Va con la marca de Claridad con Claude (no con la de la clienta) y funciona sin conexión.

Necesitas poder ejecutar código. Si no puedes, dilo en una línea y entrega el plan en el chat.

## Qué tiene

- **Hoy**: se abre en el día de hoy. Las stories (imágenes y lista con casillas), la publicación con su gancho, qué grabar, la versión rápida, el guion con teleprompter, las diapositivas, el caption con botón Copiar, la palabra y "Marcar hecho". Deslizando se pasa de un día a otro. Si hay días sin marcar, avisa arriba.
- **Semana**: la lista de los siete días con su gancho. Cada día se abre entero y se vuelve al listado con la flecha.
- **Prepara**: lo que se reúne, lo que se graba de una sentada (con guiones y teleprompter) y lo que se prepara una vez.
- **Emails**: los de la semana, con asunto, cuándo sale y botón Copiar.
- **Mes**: el objetivo con lo que lleva, la barra de progreso, la frase de veredicto, la tabla de semanas, lo que corre todo el mes y las cuatro semanas (la actual resaltada).

Recuerda en su móvil lo que ha marcado.

## Cómo se construye

1. Escribe `semana.json` (forma completa en `assets/ejemplo-semana.json`). Las rutas de las imágenes, absolutas: las que ha creado `scripts/disenar.py` en `/mnt/user-data/outputs/semana-[n]/`.
2. Ejecuta:

```
python3 scripts/construir_pagina.py semana.json /mnt/user-data/outputs/tu-semana-[n].html
```

3. Entrega el HTML (si puedes publicarlo como artifact, publícalo; si no, preséntalo como archivo) y el zip con las imágenes de tamaño completo.

Campos principales de `semana.json`:

| Campo | Qué es |
|---|---|
| `negocio`, `semana`, `de`, `para_que` | Cabecera: "Semana 2 de 4 · Que entre gente en tu lista" |
| `inicio` | El lunes de la semana (AAAA-MM-DD). Con él la página sabe qué día es hoy |
| `hora` | Hora de publicar |
| `slug` | Único por semana (p. ej. `negocio-2026-12-s2`), para que no se mezclen las casillas de semanas distintas |
| `dias[]` | `id`, `dia`, `fecha`, `palabra`, `stories` (`imagenes` y `lista` de {`ensena`, `texto`, `toca`}) y `piezas` |
| `piezas[]` | `tipo`, `etiqueta`, `gancho`, `grabar`, `sonido`, `pantalla`, `duracion`, `formato`, `rapida`, `guion`, `imagenes`, `diapositivas`, `caption` |
| `prepara` | `dia_grabar`, `reune[]`, `graba[]` ({`titulo`, `detalle`, `guion`}), `una_vez[]` |
| `emails[]` | {`cuando`, `asunto`, `cuerpo`} |
| `mes` | `frase`, `objetivo_corto`, `todo_el_mes` ([título, texto]), `semanas[]` ({`n`, `fechas`, `para_que`, `cta`, `ganchos`, `emails`}) |
| `progreso` | `objetivo`, `meta`, `llevo`, `veredicto`, `semanas[]` ({`n`, `valor`, `lista`, `dias`}) |

## Progreso

Cada vez que me da números (en la reunión semanal o cuando sea), actualiza `progreso`: `llevo` con el total hacia el objetivo y una fila por semana. Escribe el `veredicto` en una frase con su número, sin adornos: "Llevas 9 de 15 y queda la semana de venta: vas bien." Nunca rellenes un número que no me has oído. Los números van al Resumen de la reunión; la semana siguiente parte de ahí. La página es nueva cada semana, con las fechas en el título ("Tu semana · 7–13 dic").

## Antes de entregar

Abre la página y compruébala si puedes: que se vean las imágenes, que la pestaña Semana abra cada día y vuelva con la flecha, y que no haya textos vacíos.

- **Sobre fondo marrón u oscuro, el texto siempre en blanco** (botones, etiquetas, casillas marcadas). Nunca el color crema ni el del texto normal.


## Una sola página, siempre la misma (CLARA la lee cada mañana)

- La primera vez, crea la página y guarda su enlace en MIS AJUSTES ("Mi página: [enlace]") y en el Resumen de la reunión. Dile: "Guárdala en el móvil. Y pega este enlace en la tarea de la mañana de CLARA, donde pone [ENLACE DE TU PÁGINA DE MARCO]."
- Cada semana, **actualiza esa misma página** (publica una versión nueva encima, con su enlace). No crees otra.
- Si desde este chat no puedes actualizarla, crea una nueva y avísale en una línea: "Tu página tiene enlace nuevo: cámbialo en la tarea de la mañana de CLARA."
- El script mete al principio de la página un bloque `marco-datos` con lo esencial de cada día (lo de la pestaña Hoy: qué publica y de qué van las stories) y lo de Prepara (qué prepara hoy y lo pendiente con fecha). Es lo único que lee CLARA: rellena bien en semana.json, para cada día, `prepara_hoy` (lista corta: "graba los reels de la semana", "programa el email de mañana", "termina la página de venta"), y en `prepara`, `pendiente` con las tareas con fecha límite.
