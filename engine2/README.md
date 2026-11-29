# Motor de videos educativos con personajes (AByB Host)

Estilo del video "gancho y escena operador" (el que fue viral). Dos personajes que dialogan, escenas de diagrama animado, voces, música y efectos. Sale en 1080x1920, 30 fps, ~40 s.

## Personajes
- **ABYB Host** = `mascota-minimalista.mjs` (anteojos negros, capucha celeste y blanca). Explica. Rol `AB`, voz `em_alex`.
- **Operador** = `operador-tecnico.mjs` (uniforme azul, gorra, handy). Pregunta, le dice "Jefe" a ABYB Host. Rol `OP`, voz `em_santa`.
- `mascota-oficial` quedó descartada.
Son rigs SVG: cada módulo exporta una función que devuelve el dibujo según parámetros (brazos, cabeza, boca, parpadeo). `render.mjs` los pasa a PNG con resvg.

## Cómo generar un video
1. `npm i` (instala @resvg/resvg-js).
2. Bajar el modelo de voz a esta carpeta: `k.onnx` y `v.bin` (kokoro-onnx v1.0, releases de github.com/thewh1teagle/kokoro-onnx, archivos kokoro-v1.0.int8.onnx y voices-v1.0.bin). `pip install kokoro-onnx scipy pillow numpy`. ffmpeg instalado.
3. `python3 vid.py salida.mp4` (con `PREVIEW=1` solo arma una hoja de vista previa en preview.png).
4. Para un video nuevo, editar en `vid.py`: la lista `LINES` (guion: quién habla, texto en pantalla `disp`, texto hablado `say`, pausa `hold`) y los bloques de escena dentro de `compose()` (hook, diálogo, diagramas, resolución, cierre).

## Estructura de cada video
Gancho (frase + "¿Por qué?") -> diálogo Operador / ABYB Host con panel "Estado del servidor" -> 3 escenas "Dentro del servidor" -> resolución -> cierre con WhatsApp, Discord y abybhost.online.

## Audio
- Voz: Kokoro en español, sin reverb, al frente. Pronunciación: "Te Pe Ese", "Abyb", "Guasap", "pin" (ping), "Máinkraft".
- Música: `vaa.mp3` (se usa desde el segundo 0 hasta el final del video, con entrada suave y salida). Nivel `MUSIC_RMS=0.037`, baja sola cuando hablan.
- Efectos: whoosh suave en cada cambio de escena, pops y clicks en los diagramas, ding al final. Mezcla final con compresor y loudnorm a -16 LUFS.
- `audio_hq.txt` es el bloque de audio (música sintetizada de reserva, efectos, reverb y mezcla) que carga `vid.py`.

## Reglas de contenido
Sin promesas exageradas (no decir "24/7" ni "sin lag"); mostrar "EJEMPLO ILUSTRATIVO" en los diagramas.
