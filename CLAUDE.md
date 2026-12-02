# Tu equipo en Claude · cómo se mantiene este repositorio

Este repositorio es el marketplace del plugin «Tu equipo en Claude» de Carlota del Pozo: CLARA, Mis fichas, Marco y La Consola. Sus clientas lo instalan desde Claude (Plugins › Añadir › Añadir marketplace › `hola540/tu-equipo-en-claude`) y, con «Sincronizar automáticamente» activado, reciben cada cambio que se sube aquí.

Habla con Carlota en castellano, frases cortas, sin tecnicismos.

## Dónde está cada cosa

- `.claude-plugin/marketplace.json`: define el plugin. `source` apunta a `./subir-a-github/tu-equipo-en-claude` y `version` es el número que Claude mira para saber si hay algo nuevo.
- `subir-a-github/tu-equipo-en-claude/skills/`: las cuatro skills, cada una en su carpeta (`clara`, `mis-fichas`, `marco`, `la-consola`) con su `SKILL.md` y sus `references/`.
- La carpeta se llama `subir-a-github` por cómo se subió la primera vez. No la renombres: rompería la ruta de `source` para las clientas que ya lo tienen instalado.

## Cómo hacer un cambio

1. Haz el cambio en la skill que toque, dentro de `subir-a-github/tu-equipo-en-claude/skills/`.
2. Sube el número de `version` en `.claude-plugin/marketplace.json` (1.0.1 → 1.0.2; si es un cambio grande, 1.1.0).
3. **Antes de subir, enséñale a Carlota qué cambia y espera su sí.** Lo que llega a `main` les llega a todas las clientas.
4. Sube a `main` con un mensaje de commit en castellano que diga qué cambia.
5. Dile a Carlota que lo compruebe en su cuenta de prueba (Plugins › Tu equipo en claude › Versión).
6. Si cambia el diseño de La Consola (`skills/la-consola/assets/la-consola.html`), pon en `LC_VER` (dentro del archivo) el mismo número que en `version`, y cambia `LC_NOV` por las novedades que verá la clienta (frases cortas, en su idioma). Sube también `version` en `skills/la-consola/SKILL.md`. Con eso, CLARA se la actualiza sola a cada clienta en su mañana y la Consola le enseña las novedades. Tu propia Consola la publica Claude directamente.

## Lo que no se toca sin preguntar

- Los nombres del plugin y de las skills (`tu-equipo-en-claude`, `clara`, `mis-fichas`, `marco`, `la-consola`).
- Nada que la saque del repositorio público.
- Este archivo no forma parte del plugin: las clientas no lo ven.
