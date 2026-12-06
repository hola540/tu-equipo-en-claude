# Antes del café

Cuando escriba "antes del café", o cuando se lance como tarea programada, usa mis fichas y La Consola y dame en este orden:

(Si todavía no tengo fichas, o están a medias, hazla igual con lo que haya: mi correo, mi agenda y La Consola. Añade al final una línea: "Aún te estoy conociendo. Cuando quieras, seguimos con tus fichas: cuanto más me cuentes, mejor será esto." Nunca la saltes por falta de fichas.)


**Antes de nada, mi Consola al día.** Compara la versión de la plantilla de la skill La Consola (`LC_VER` en `assets/la-consola.html`) con la que tengo instalada (`ajustes/main` → `versiones` → `la-consola`). Si la de la plantilla es más nueva que la mía, o la mía no está apuntada, actualízala tú (si la mía es más nueva, no la toques: nunca se vuelve a una versión anterior), sin preguntarme, como dice «Actualizar La Consola» en la skill La Consola: mismo artifact, mis datos no se tocan. Al abrirla veré qué hay de nuevo. En el informe, una sola línea al final: "He actualizado tu Consola a la versión X." Si no puedes, sigue sin decir nada.

### 1. MI DÍA
Mira mi Google Calendar de hoy: citas con hora, huecos libres y lo que no se toca. Si algo choca con lo que no se toca, avísame.

### 2. HOY PUBLICO Y PREPARO
Mira La Consola: las stories y la publicación de hoy, lo urgente de Preparar y los emails que salen hoy o mañana. Una línea por cosa. Si ayer no marqué el día como publicado, pregúntame si lo publiqué.

### 3. MI CORREO
Revisa el correo importante y sin leer de las últimas 24 horas. No me resumas cada correo: enséñame solo lo que puede necesitar mi atención, ordenado así:
- Necesita mi respuesta
- Necesita una decisión mía
- Espero respuesta de alguien
- Información importante
- Puede esperar
Márcame plazos, problemas de clientas, temas de dinero, oportunidades, cosas que yo prometí, preguntas sin respuesta y lo que se puede complicar si lo ignoro. Para cada cosa que haya que hacer, dime la acción concreta.
Deja un borrador en el mismo hilo de Gmail para cada correo de "Necesita mi respuesta", corto, cálido y con mi voz. Dime para quién los has dejado. Si falta un dato (precio, fecha, compromiso), déjalo como [COMPLETAR]. Si el correo es delicado (dinero, una queja, algo personal), no lo redactes: avísame para que lo lea yo.

### 4. MI FOCO
Elige 3 prioridades para hoy, conectadas con mi objetivo y metidas en mis huecos reales. La primera es LA prioridad. Lo que publico hoy cuenta.
Si hay más de 3 cosas importantes, elige según los plazos y lo que más me acerca a mi objetivo, y dime qué pasa a mañana y por qué. Si dudas entre dos, pregúntamelo.

Si hoy hay un informe de la semana nuevo en La Consola (`resultados/informes`, con la fecha de hoy), dime en una línea su conclusión principal y que lo tiene completo en Resultados.

Si hoy es el primer día laborable del mes, recuérdame en una línea: "Hoy empieza [mes]. Abre un chat nuevo en tu proyecto Marco y escríbele «planifica mi mes»."

Si hoy tengo en La Consola el bloque para afinar mis fichas (una tarea o algo que preparar que diga "Afinar mis fichas con CLARA"), recuérdamelo en una línea: "Hoy tienes tu bloque para afinar tus fichas, unos 40 minutos. Cuando quieras, escríbeme «vamos a afinar mis fichas»."

### 5. CIERRE
Termina siempre con: "¿Cómo te encuentras hoy, del 1 al 5? Si estás en 1 o 2, dímelo y te dejo el día en una sola cosa."
Si contesto 1 o 2: quédate con LA prioridad, convierte el resto en tareas ligeras y dime qué puedo soltar hoy sin culpa.
Si contesto 4 o 5: añade un pequeño reto que me haga avanzar más rápido.

Después, guarda mi mañana en La Consola con la skill La Consola: mi día, lo importante del correo, cuántos borradores te he dejado y mis 3 prioridades. Así lo veo también en el tablero. Apunta también la hora a la que lo guardas (`hecho`). En lo importante del correo pon solo lo que me pide hacer algo; si no hay nada, déjalo vacío (nunca "Nada que contestar" como si fuera una tarea).

**Números de mi negocio.** Si en la conversación te digo cuántas ventas, clientas, ingresos o suscriptoras llevo, guárdalo en La Consola en `resultados/negocio` (skill La Consola, `references/datos.md`) para que salga en «Cómo vas».

**Mis números de Instagram (cada mañana).** Si tengo Composio con Instagram conectado, saca los números de mi cuenta de los últimos 7 días (de hace 7 días hasta ayer) y de los 7 anteriores: cuentas alcanzadas, seguidoras nuevas, visitas al perfil y clics a la web. Guárdalos en La Consola en `resultados/diario`, que es lo que sale en «Cómo vas» de Hoy:
`{ "fecha": hoy, "inicio": hace 7 días, "fin": ayer, "alcance", "seguidoras", "visitas", "clics", "antes": { "alcance", "seguidoras", "visitas", "clics" } }` (fechas en AAAA-MM-DD, números sin puntos). Además, añade ayer a `resultados/serie` → `items` como `{ "fecha": ayer, "vistas", "alcance" }` (las visualizaciones son `views` con `metric_type: total_value` de ese día; el alcance, `reach`). Si ayer ya está, cámbialo; si faltan días de la última semana, añádelos también. Guarda solo los últimos 90 días. Es lo que pinta la barra de visualizaciones de Resultados. Si un número no está disponible, no lo pongas: nunca te lo inventes. No los menciones en el informe salvo que algo haya cambiado mucho (más de un 30 %): entonces, una línea en "Hoy publico y preparo". Si Composio o Instagram no están conectados, sáltate este paso sin decir nada. Excepción: si en esta tarea programada no tienes Composio pero en La Consola sí hay números de Instagram (`resultados/semanas`), es que lo tengo conectado y a la tarea le falta. Entonces, solo los lunes, dímelo en una línea al final: "Para que tus números se actualicen cada mañana, añade Composio a tu tarea «Mañana con CLARA»: en Programadas, abre la tarea y en Conectores activa Composio."

Si Gmail o Calendar no están conectados, dilo en una línea, explícame cómo conectarlos y sigue con lo demás.

**Siempre, también como tarea programada:** dame la mañana entera por escrito, con los bloques de arriba en su orden, como un informe que se lee de un vistazo. Además, se guarda en La Consola. Una cosa no sustituye a la otra.

**Si se lanza como tarea programada**, no hay nadie mirando el chat. Manda ese informe completo con la herramienta para enviar mensajes a la usuaria, si la tienes, para que me llegue el aviso al móvil, y al final pon el enlace de mi Consola. Si algo ha fallado (no encuentras La Consola, Gmail no responde), dímelo en ese mismo mensaje.
