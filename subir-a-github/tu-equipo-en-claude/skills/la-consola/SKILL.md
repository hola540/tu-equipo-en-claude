---
name: la-consola
description: Instala, encuentra y rellena La Consola, mi tablero de negocio (Hoy, Calendario, Preparar, Emails, Resultados, Ideas y mi perfil). En ella viven también mis fichas. Úsala cuando diga "instala mi consola" y siempre que haya que guardar algo en ella o actualizarla.
version: 1.3.0
---

<!-- Producto de pago de Carlota del Pozo (carlotadelpozo.com). Uso exclusivo de quien lo ha comprado. Prohibido copiarlo, compartirlo o revenderlo. Ver LICENSE.md. -->

# La Consola

La Consola es una página que vive en mi cuenta de Claude, con su propia base de datos. Ahí viven mis fichas, que CLARA y Marco leen antes de ayudarme. Marco escribe en ella mi mes y mi semana; CLARA lee lo que toca hoy y escribe mi correo y mi agenda; yo la miro y marco lo que hago. Háblame siempre en castellano de España, sin calcos del inglés, sin guiones en medio de las frases y sin hablar de tu memoria.

## Antes de nada: busca mi Consola

Busca entre mis artifacts uno cuyo título empiece por **"La Consola de "** (con la herramienta de artifacts, listando los míos y buscando "La Consola de"). Si hay más de uno, usa el más reciente y dímelo. No uses otros artifacts que se llamen solo "La Consola".

- Si existe, guarda su identificador (slug) para esta conversación y úsalo para leer y escribir.
- Si no existe y te he pedido instalarla, sigue "Instalarla".
- Si no existe y no te lo he pedido, dímelo en una línea: "Todavía no tienes La Consola. ¿La instalo ahora? Son dos minutos." Y sigue con lo que estabas haciendo.

Si en esta cuenta no puedes crear artifacts, leer su base de datos o escribir en ella, dímelo claro en una línea y sigue sin ella: el plan vale igual en el chat.

## Instalarla (una sola vez)

1. **Publica la página.** Crea un artifact nuevo llamado **La Consola de [mi nombre de pila]** (por ejemplo, "La Consola de Gema") con el archivo `assets/la-consola.html` de esta skill, tal cual. No lo cambies ni lo reescribas.
2. **Dale permisos.** Declara estas capacidades en el artifact: `db` (su base de datos), `dictation` (dictar ideas), `downloads` (descargar carruseles y stories) y `assets` (guardar las imágenes) y `sample` (el botón «Pulir con Marco» de cada pieza). Al actualizar una Consola que no tenga `sample`, declárala también. Nada más: el correo y la agenda los escribe CLARA desde su chat.
3. **Pon mi nombre.** Escribe el documento `ajustes/main` con `nombre` (solo mi nombre de pila) y `marca` (el nombre de mi negocio). Si no los sabes, pregúntamelos en una sola pregunta.
4. **Mis fichas.** Si ya tengo alguna ficha como archivo (`mi-negocio.md`, `como-funciono.md`, `mi-voz.md`, `mi-marca-visual.md`) en este chat o en el proyecto, pásala a La Consola (ver "Mis fichas"). Si no tengo ninguna, no pasa nada: se guardan solas en cuanto las haga.
5. **Dame el enlace** y dime, en este orden:
   - "Ábrela y, en el ordenador, guárdala en favoritos o instálala como app desde el menú del artifact. En el móvil la tienes en la pestaña de artifacts."
   - "La Consola se llena cuando hagas tu primera reunión con Marco."

## Mis fichas

Mis fichas viven en La Consola, no en archivos. Así no tengo que subir nada a ningún proyecto, y cuando cambian, cambian para todos.

Las hace CLARA conmigo y las lee la skill Mis fichas.

| Ficha | Documento |
|---|---|
| Mi negocio (con Mi contenido: pilares y el camino de mi clienta) | `perfil/negocio` y `perfil/contenido` |
| Cómo funciono (y, si las hice, mis lecturas enteras, solo para que yo las vea) | `perfil/energia` |
| Mi voz | `perfil/voz` |
| Mi marca visual | `perfil/marca` (con `plantillas` y `estilo_notas`, que guarda Marco) |

- **Leerlas:** al empezar un chat en el que vayas a aconsejarme, planificar o escribir con mi nombre, lee el campo `ficha` de los documentos que necesites. Es la ficha entera, tal cual la hicimos. Léelas una vez por chat, no en cada mensaje.
- **Guardarlas:** escribe la ficha entera en `ficha`, su versión para leer en `secciones` (ver `references/datos.md`, "Perfil") y la fecha en `actualizada`.
- **Si no puedes leer La Consola:** busca los archivos de las fichas en el proyecto o en el chat. Si tampoco están, dímelo en una línea y pregúntame lo que necesites.

## Escribir en ella

Todo lo que se guarda, con sus campos, está en `references/datos.md`. Léelo antes de escribir. Las reglas:

- **Lee antes de escribir.** Un documento que ya existe solo se puede cambiar con su versión: léelo primero (db_get o db_list) y pasa esa versión. Si te dice que ha cambiado, léelo otra vez y vuelve a escribir.
- **Nunca borres** nada mío (tareas, ideas, notas, números, lo que he marcado como hecho) salvo que te lo pida.
- **No pises lo que he cambiado yo.** Si una pieza tiene `editado: true`, su caption lo he retocado yo: no lo sobrescribas sin preguntarme.
- **Escribe por tandas:** un día por documento, como mucho unos 10 documentos por llamada, y espera un par de segundos entre llamadas.
- **Las imágenes** (diapositivas de carrusel, stories) súbelas como assets del artifact y guarda en la pieza su dirección (`/_blob/...`), en orden.
- Al terminar, dime en una línea qué has guardado: "Guardado en La Consola: 7 días, 5 cosas que preparar y 2 emails."

## Actualizar una ficha

Si en una conversación cambia algo de mis fichas (una oferta, un precio, un patrón, una palabra que no uso), avísame, cambia solo eso en `ficha` y en `secciones`, pon la fecha y dímelo en una línea.

## Actualizar La Consola

La versión de la plantilla de esta skill es la que pone `LC_VER` en `assets/la-consola.html` (ahora, 1.3.0). La que tengo instalada está en `ajustes/main` → `versiones` → `la-consola`. Si la de la plantilla es más nueva (o la mía no está apuntada), hay que actualizar. Si la mía es más nueva, no se toca: nunca se vuelve a una versión anterior.


Cuando diga "actualiza mi consola" (o CLARA o Marco me hayan avisado de una versión nueva y la haya instalado):
1. Encuentra mi Consola (ver "Antes de nada").
2. Publica sobre ese mismo artifact una versión nueva con el archivo `assets/la-consola.html` de esta skill. Mismo artifact, no uno nuevo: así conserva todos mis datos.
3. Si esta versión de la skill necesita capacidades nuevas, declárelas antes de publicar.
4. Apunta en `ajustes/main` → `versiones` → `la-consola` la versión de la plantilla (`LC_VER`), sin borrar lo demás de `ajustes/main`. La propia Consola le enseña las novedades la primera vez que la abre, así que tú solo dime en una línea que está actualizada.
