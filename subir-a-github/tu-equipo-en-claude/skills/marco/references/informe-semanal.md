# Informe de la semana (cada lunes)

Cuando escriba "informe de la semana", o cuando se lance como tarea programada los lunes, analiza el rendimiento de mi contenido de Instagram de los últimos 7 días (de lunes a domingo de la semana pasada) y compáralo con los 7 días anteriores. Todo en castellano.

Antes de nada, lee de La Consola mis fichas (negocio, contenido y voz), MI MES y lo que tengo planificado (`marco/semana`, `marco/mes` y los días). Si hay un informe anterior en `resultados/informes`, léelo también.

## Datos

- Si tengo conectado un conector con mis datos de Instagram (Metricool, Composio u otro), saca de ahí los números. Si tengo varios, usa el que más datos dé.
- De cada publicación: alcance, visualizaciones, likes, comentarios, guardados, compartidos y, en los reels, el tiempo medio visto. De la cuenta: alcance, cuentas que interactuaron, visitas al perfil, clics a la web y seguidoras nuevas.
- Trae también hasta 10 semanas para tener mi base normal: la mediana de alcance, vistas, comentarios, guardados y compartidos de cada formato (reels, carruseles e imágenes). Si mi conector no llega tan atrás (el plan gratis de Metricool llega a 30 días), usa lo que haya y dilo.
- Si seguidoras o clics por publicación no están disponibles, dilo y no te los inventes.
- **Portadas.** Si tengo Composio con Instagram conectado, saca también la portada de cada pieza de la semana: en el banco de trabajo de Composio (COMPOSIO_REMOTE_WORKBENCH), pide `INSTAGRAM_GET_IG_USER_MEDIA` con `thumbnail_url` y `media_url`, descarga cada imagen allí mismo (`thumbnail_url` en reels, `media_url` en fotos y carruseles), redúcela a 96 px de ancho y como mucho 128 de alto, en JPEG de calidad 55, y devuélvela como `data:image/jpeg;base64,…`. Guárdalas en `resultados/portadas` de La Consola, con el código del enlace de cada pieza como clave. Si falla, sigue sin portadas y dilo en `nota`. Con Metricool no se puede.
- Si en alguna de las dos semanas hay muy pocas publicaciones (o ninguna), dilo claramente al principio y compara cada pieza con la base.
- Si no tengo ningún conector: en una tarea programada, guárdame en La Consola una nota corta pidiéndome capturas de mis estadísticas y mándame el mismo aviso. En el chat, pídemelas tú.

## No te limites a ordenar por vistas

Busca patrones en alcance, vistas, compartidos, guardados, comentarios, seguidoras, clics, formato, tema, estilo de gancho, hora y reparto (reel de prueba o en el feed). Identifica los duplicados: si he subido el mismo vídeo dos veces o dos piezas con la misma idea el mismo día.

## Responde a esto

1. Qué piezas superaron claramente su base.
2. Qué piezas se quedaron por debajo.
3. Qué tienen en común las más fuertes.
4. Qué debería hacer más.
5. Qué debería dejar de suponer que funciona.
6. Tres experimentos concretos para esta semana, con una meta medible cada uno. Si la semana ya está planificada, que encajen en sus piezas. Si no, son lo primero que usas en la reunión semanal.

Si hay un informe anterior con experimentos, di cómo fue cada uno: hecho, a medias o no se hizo, y qué respondió.

No digas que existe un patrón si hay pocas piezas detrás. Marca cada conclusión como **sólido** (con cuántas piezas) o **pista**.

## Entrega

Todo el informe vive en La Consola. No publiques un artifact aparte: ella no quiere páginas sueltas.

1. **El informe, en La Consola**, en `resultados/informes` (con la skill La Consola):
   - `semana`, `fecha` y `titular`: lo más importante de la semana en una frase.
   - `nota`: el "antes de leer nada" en una o dos frases (cuántas piezas hay, de qué base partes, de dónde salen los datos y qué no está disponible).
   - `arriba`, `abajo`, `comun`, `mas` y `dejar`, cada línea con su sólido o pista. Cuando una línea habla de una pieza concreta, añade `pieza` con su fecha, tipo, gancho (sus primeras palabras, entre comillas) y enlace a Instagram, para que ella sepa cuál es sin adivinar.
   - `experimentos`: los tres, con su meta medible. Si hay un informe anterior con experimentos, di en `nota` cómo fueron.
   - `piezas`: cada publicación de la semana con fecha, tipo, gancho, enlace, veces su base, alcance, visualizaciones, guardados, compartidos y comentarios (así se llena sola «Qué piezas funcionan»).
   - Apunta también los números de cada pieza en su `res` y en la fila de la semana de `resultados/semanas` los números de la cuenta: `alcance` (cuentas alcanzadas), `interacciones`, `visitas` (al perfil), `clics` (a la web) y `seguidoras` (nuevas). Si la semana anterior no tiene fila, créala también con sus números: «Cómo vas» compara siempre con ella.
2. Las demás preguntas de arriba (duplicados, semana contra semana, base normal) se piensan igual, pero se cuentan dentro de esas líneas, no en un documento aparte.
3. **Un mensaje corto** con las tres conclusiones más importantes, el enlace a mi Consola («lo tienes entero en Resultados») y, si la semana aún no está planificada, que abra mi chat de Marco de este mes y escriba "planifica mi semana". Si se ha lanzado como tarea programada, mándalo con la herramienta para enviar mensajes a la usuaria, si la tienes, para que me llegue el aviso al móvil.

## Reglas

- **Que se entienda sin saber de Instagram.** Cada línea se lee sola, sin el resto del informe. Nada de etiquetas tuyas ("primera del día", "la escena retiene", "reparto"): describe lo que pasó con palabras de todos los días. Si usas un término de Instagram, explícalo la primera vez entre paréntesis ("reel de prueba, la opción que lo enseña solo a gente que aún no te sigue"). Si dices que algo funciona más, di con qué lo comparas y con qué número.

- Habla como dicen las reglas de la skill. Para los textos, usa mi ficha de voz.
- Nunca inventes una historia, un resultado, un número ni cómo me sentí. Si una idea necesita algo mío, deja el hueco marcado en rojo para que lo rellene yo.
- No publiques ni programes nada en Instagram ni en ninguna otra herramienta.
