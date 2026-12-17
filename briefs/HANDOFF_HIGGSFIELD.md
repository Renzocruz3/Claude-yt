# Traspaso a una sesión nueva con el conector completo de Higgsfield

**Rama con todo el trabajo:** `claude/laughing-brahmagupta-qav89r`. PR: Renzocruz3/Claude-yt#1. Si la sesión nueva arranca en `main`, haz checkout de esa rama primero.

## Qué hay hecho
| Video | Archivos | Cómo se hizo |
|---|---|---|
| V3 "Regalo de Navidad" (caricatura 3D, 14 s) | `videos/dona_chela/V3_navidad_9x16.mp4` / `_4x5.mp4` | vidIQ: imágenes clave + Veo 3.1 Fast con voz nativa |
| V2 "El motorizado" (IA realista + tomas reales, 11 s) | `videos/dona_chela/V2_motorizado_realista_*.mp4` | Veo 3.1 Fast + tomas recortadas del META 01 + voz del motorizado en off |
| "Le dicen comino negro… pero no es comino" (30 s) | `videos/no_es_comino/no_es_comino_*.mp4` | Veo Lite (planos sin diálogo) + Veo Fast (señora) + narración vidIQ. El script de montaje está en `videos/no_es_comino/edit_nec.py` |

## Siguientes guiones (en orden)
Están completos en `briefs/GUIONES_30s_calentamiento.md`:
- **#2** "La lata de galletas"
- **#3** "La tía que ya fue estafada"
- **#4** "POV: tu suegra hace inventario"

## Reglas que no cambian
Cumplir `briefs/BRIEF_HIGGSFIELD_v2.md` y la sección de reglas de los guiones:
- **Nada de salud:** cero promesas de salud.
- **Nada de venta:** sin CTA, sin precio, sin WhatsApp.
- **Nada de testimonios:** solo personajes de ficción.
- **Etiqueta de IA:** activar "Información de IA" en Meta al subir el anuncio.

## Lo aprendido en producción
- **El frasco en primer plano va solo en tomas reales.** La IA deforma la etiqueta.
- **Veo rechaza animar a ciertas personas:**
  - Niños que interactúan con adultos o con el producto.
  - Un joven fotorrealista hablando a cámara (rechazado 3 veces).
  - Solución: dejarlos de fondo o con la voz en off.
- **La IA agrega palabras al final de cada línea** ("Sí, señora", "Gracias"). Hay que transcribir y recortar.
- **Transcripción:** ElevenLabs speech-to-text funciona en el plan gratis.
- **Música:** ElevenLabs sound-generation funciona gratis. La API de música y las voces de la biblioteca (por ejemplo "David Peruano") piden plan de pago.
- **Tomas reales disponibles:**
  - Solo el META 01: frasco "100 MG", en 360p, con letreros que hay que recortar.
  - El usuario confirmó que esas tomas son suyas.
  - Faltan tomas nuevas del frasco actual: etiqueta girando, cápsula, frasco en la lata.
- **Referencias:** las imágenes de referencia de personajes y del frasco están en `referencias/`.
- **Montaje:** subtítulos Inter Black blanco con borde, palabra clave en amarillo, a la altura del pecho (MarginV 450). Música unos 18 dB por debajo de la voz. Voz normalizada a −14 LUFS. Recorte 4:5 = `crop=720:900:0:190`.
