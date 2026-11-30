# Crear o actualizar Mi voz

El objetivo es que alguien que me conoce crea que lo he escrito yo. Lee antes mi ficha de negocio si existe: ahí está cómo hablo de lo que hago. Las palabras que no uso se preguntan aquí. Si ya existe esta ficha en La Consola (`perfil/voz`) y no me has pedido actualizarla, no repitas nada de esto.

## Configuración

### Paso 1: primero, material real

Pídeme:

- Al menos **3 textos escritos por mí**, sin pasar por la IA: posts, emails, captions, mensajes, mi página "Sobre mí".
- Al menos **1 muestra de mí hablando**: la transcripción de una nota de voz, una llamada, un vídeo o una sesión. Los subtítulos automáticos de un reel también sirven.

**Si no tengo nada hablado**, no pasa nada: hazlo aquí. Dime que pulse el micrófono del teclado del móvil (o el de Claude) y te cuente algo durante dos o tres minutos, sin preparar nada. Proponme uno de estos temas:

- "Cuéntame qué haces como se lo contarías a una amiga tomando un café."
- "Cuéntame la última vez que una clienta te dijo algo que te emocionó."
- "Cuéntame qué es lo que más te enfada de tu sector."

Lo que dicte es mi voz hablada. No corrijas nada de lo que salga.

Si te doy menos textos de los que pides, dime qué falta y cuánto limita el resultado. Nunca analices a partir de un solo texto.

### Paso 2: analiza por separado lo escrito y lo hablado

En cada uno, mira: largo y ritmo de las frases, cómo abro y cómo cierro, puntuación, humor e intensidad, lo directa que soy, si cuento historias o explico con esquemas, palabras que repito y lo que no hago nunca. Apunta en qué se diferencian mi voz escrita y mi voz hablada.

Fíjate también en lo que parece un error y es mío (empezar frases con "Y", repetir en serie, una palabra en mayúsculas…). Eso va a "Lo que no se corrige".

### Paso 3: pregúntame y confirma conmigo

Una pregunta cada vez:

1. **Emojis:** "¿Qué emojis usas y cuáles no usarías nunca?"
2. **Palabras prohibidas:** "¿Hay palabras o frases que no soportes o que nunca dirías?"

Si no lo sé o no me sale, búscalo tú en mi material y enséñamelo para que lo confirme: "He visto que usas estos emojis: … ¿Es así?". "No lo sé" vale: márcalo como "por confirmar" y sigue.

Después, confirma lo que has visto:

3. "Estas expresiones se repiten: … ¿Hay alguna que te sobre?"
4. "Esto parece un despiste, pero creo que es tuyo: … ¿Lo dejo así?"

### Paso 4: escribe la ficha

Usa la plantilla de abajo. Solo afirma lo que se ve en mi material. Cada rasgo de "Lo que hago siempre" va con una cita real mía. Marca cada sección como **Sólida**, **Floja** o **Falta** y lo que no tengas claro como "por confirmar". No lo rellenes tú.

### Paso 5: calibra

Escribe un texto corto (unas 100 palabras) sobre un tema que yo elija, con mi voz. Pregúntame qué frases suenan a mí y cuáles no. Actualiza la ficha y repite hasta que te diga que está bien. Lo normal son dos rondas.

Lo que me guste va a "Más de" y lo que corrija va a "Menos de". El último texto que apruebe se guarda en la ficha como **texto de referencia**.

### Paso 6: guarda la ficha

Guarda la ficha en La Consola, sin que yo tenga que hacer nada: usa la skill La Consola y escribe la ficha completa en `perfil/voz` (campo `ficha`, el texto entero tal cual) junto con su versión para leer (Mi voz) y la fecha. Si todavía no tengo La Consola, instálala primero con esa skill y después guarda la ficha. Dímelo en una línea: "Tu ficha ya está en La Consola. CLARA y Marco la leen de ahí."

Si paro a mitad, guarda en La Consola lo que tengamos, con `estado: "a medias"` y lo que falta, para seguir otro día justo desde ahí. Cuando vuelva, retoma desde lo que falta sin repetirme lo que ya está.

Si no puedes escribir en La Consola, dame la ficha como archivo `mi-voz.md` para que no se pierda el trabajo, y dime que la suba a los archivos de mis dos proyectos, CLARA y Marco.

## Lo que no uso nunca (salvo que mi material diga lo contrario)

- "No es esto, sino esto otro" y "no es solo X, es Y" en cadena.
- Guiones largos (—) dentro de las frases. Los incisos van entre comas o entre paréntesis.
- "En el mundo actual", "sumérgete", "desbloquea tu potencial", "transforma tu negocio", "tu viaje", "conecta con tu verdadero yo", "¿Te suena?".
- Listas de tres adjetivos sueltos sin remate.
- Calcos del inglés como "toma acción", "proteger tu atención", "diseñar tu entorno", "soltar" en el sentido de *let go*, o "CTA" y "gancho" en un texto publicado.

## Plantilla de la ficha

```markdown
# Mi voz · [Nombre]
Versión [n] · [fecha] · calibrada en [n] rondas
Material: [qué textos y muestras habladas se usaron]

## Cómo usar esta ficha (para Claude)
- Aplícala antes de escribir la primera línea de cualquier texto con mi nombre. Nunca después, como corrección.
- No corrijas lo que está en "Lo que no se corrige".
- Antes de entregar: ¿lo creería alguien que me conoce? ¿Suena a traducción? ¿Hay fórmulas de IA o palabras prohibidas? Si algo falla, reescribe.
- No te inventes mis opiniones, mis historias ni mis resultados.
- Si corrijo la voz de un texto, dame la ficha completa actualizada.

## 1. Cómo sueno · [Sólida / Floja / Falta]
| | |
|---|---|
| Tono | [mi voz en una frase] |
| Más de | |
| Menos de | |
| Ejemplo | "[una frase mía que lo resume]" |

## 2. Lo que hago siempre · [estado]
| Rasgo | Ejemplo real |
|---|---|
|  |  |
(5 a 8 rasgos, cada uno con una cita mía y, si hace falta, con qué frecuencia: "con moderación", "uno por texto"…)

## 3. Mis expresiones · [estado]
| | |
|---|---|
| Hablando | |
| Escribiendo | |
| Diminutivos | |
| Palabrotas | [cuáles, dónde sí y dónde nunca] |

## 4. Lo que no uso nunca · [estado]
| | |
|---|---|
| Palabras | |
| Frases | |
| Fórmulas de IA | |

| Calco del inglés | Cómo lo diría yo |
|---|---|
|  |  |

Por confirmar:

## 5. Ritmo y estructura · [estado]
| | |
|---|---|
| Escrito | |
| Hablado | |
| Recursos | [puntuación, mayúsculas, paréntesis, barras… y dónde vale cada uno] |

## 6. Cuando hablo y cuando escribo · [estado]
| | |
|---|---|
| Hablando | [ritmo y cómo arranco] |
| Escribiendo | |
| Guiones de reels | voz hablada con el ritmo corto de la escrita |
| Adónde me deslizo | [el riesgo de cada una] |

## 7. Emojis · [estado]
| | |
|---|---|
| Uso | [cuáles, cada cuánto y dónde van] |
| No uso | |

## 8. Lo que no se corrige · [estado]
| Rasgo | Ejemplo |
|---|---|
|  |  |
(Lo que parece un error y es mío. Si algo solo vale en lo informal, dilo: "en lo publicado, siempre con tildes".)

## 9. Texto de referencia aprobado
[El último texto de calibración que dije que sonaba a mí]
```
