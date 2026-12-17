# BRIEF v2 · Videos caricatura 3D "Serie Doña Chela" — para hacer en Higgsfield

> Pásale este archivo + la carpeta `referencias/` a otro Claude con Higgsfield (conector **completo**, no el de solo lectura).
> Tarea: hacer **3 videos verticales de ~20-22 s** en el mismo estilo del ejemplo aprobado `referencias/ejemplo_aprobado_suegra.mp4`.
> **Orden de producción: V3 (Navidad) PRIMERO**, luego V2 y V4.

---

## 0. Cambios respecto a la v1
| # | Cambio | Motivo |
|---|---|---|
| 1 | Todos los prompts dicen **"white bottle with black label"** (antes algunos decían *black bottle*) | El frasco real es blanco; la IA iba a generarlo negro |
| 2 | Cada prompt de video indica **quién habla y quién calla** | Evita que el lip-sync anime al personaje equivocado en planos de dos |
| 3 | V2-T3: se quitó la "caja" y se separó *oler* → *hablar* | La caja no existía; oler y hablar a la vez no se puede actuar |
| 4 | V4-T2: se quitó "silba" | No puede silbar y hablar en la misma toma |
| 5 | V4-T3: *"¡con razón andas tan contenta!"* → **"¡Con razón no lo sueltas!"** | La versión anterior sugería un beneficio (ánimo/bienestar): riesgo con Meta/DIGESA |
| 6 | V2-T2: la línea del lote queda **condicionada** (ver nota) | Solo se puede decir si el producto real trae sello y lote |
| 7 | Nueva sección **Etiqueta del frasco** | La IA deforma el texto de la etiqueta |
| 8 | Nueva sección **Zona segura 9:16 / 4:5** | El recorte 4:5 pierde ~30 % de alto; Reels tapa el 20 % inferior |
| 9 | Voces: se recomienda **voz aparte + lip-sync** como opción principal | El audio nativo de los modelos de video suele salir con acento mexicano o español |
| 10 | V3 pasa a ser prioridad | Hoy es 17-dic: hay que publicarlo antes del ~20-dic para que sirva |

---

## 1. Qué es y para qué
- **Producto:** aceite de comino negro etíope en cápsulas blandas. **Frasco BLANCO con etiqueta NEGRA** "ETHIOPIAN BLACK SEED OIL", 60 cápsulas. Foto real: `referencias/frasco.jpg`.
- **Uso:** anuncios de Meta (Facebook/Instagram Reels) para Perú. El objetivo es que la gente escriba por WhatsApp, pero **el video NO lo pide**.
- **Estilo "vende sin vender":** una mini historia de comedia familiar que se ve por entretenimiento. El producto aparece natural dentro de la historia.

## 2. Reglas OBLIGATORIAS
| ✅ Sí | ❌ No |
|---|---|
| Diálogo en **español peruano**, natural, con lip-sync | ❌ Nada al final tipo "compra", "escríbenos", "WhatsApp", botones ni precios |
| Termina en el **remate** (el chiste) y corta | ❌ Promesas de salud, **ni explícitas ni implícitas** (cura, baja de peso, defensas, dolor, energía, ánimo, "te sientes mejor"…) |
| Ritmo **rápido**: sin pausas muertas, cada frase entra enseguida | ❌ Silencios al inicio o final de cada toma |
| Subtítulos grandes, palabra clave en amarillo | ❌ Que el personaje cambie de cara entre tomas |
| Música de fondo **muy baja**, por debajo de la voz | ❌ Palabras inventadas por la IA (cortarlas) |
| 9:16 (720x1280) + versión 4:5 para el feed | ❌ Close-up solo de Rosa (mejor planos medios o abiertos) |
| **Un solo personaje habla por toma** | ❌ Dos personajes moviendo la boca en la misma toma |
| Frasco **blanco con etiqueta negra** en todas las tomas | ❌ Frasco negro, de otro color o con otra forma |

## 3. Estilo visual
Caricatura 3D tipo película animada (personajes **propios**, no copiar personajes de ningún estudio), cálida y luminosa, casa peruana de clase media: cocina con azulejos, platos decorativos en la pared, mesa de madera. Mira `referencias/chela_y_rosa_cocina.jpg`.

**Style key (pegarlo en TODOS los prompts):**
`3D animated cartoon, warm cozy lighting, Peruvian home, expressive faces, soft detailed textures, vertical 9:16, characters centered in frame`

**Product key (pegarlo en TODOS los prompts donde salga el frasco):**
`small WHITE plastic supplement bottle with a BLACK label and white cap, exactly like the reference photo`

> No escribir "Pixar" ni nombres de estudios en los prompts.

## 4. Personajes (mantener idénticos)
| Personaje | Descripción para el prompt | Referencia |
|---|---|---|
| **Doña Chela** (la suegra, protagonista) | Peruvian grandmother ~70, grey hair in a bun, big round glasses, striped Andean shawl (red, blue, yellow), floral blouse. Suspicious but sweet. | `chela_y_rosa_cocina.jpg`, `chela_lupa_puerta.jpg`, `chela_sala.jpg` |
| **Rosa** (la nuera) | Woman ~30, long dark brown hair tied back, green t-shirt. Calm, ironic. | `chela_y_rosa_cocina.jpg` |
| **Motorizado** (V2) | Young delivery courier, black helmet, grey/black jacket, motorcycle at the door. | `chela_lupa_puerta.jpg` |
| **Nieto** (V3) | 8-year-old boy, red Christmas sweater. | — (crear imagen base y reusarla) |
| **Doña Pocha** (V4, la comadre) | Chubby older woman, short curly hair dyed reddish, big gold earrings, purple cardigan, big handbag. Nosy. | — (crear imagen base y reusarla) |

**En Higgsfield:** crear primero a Chela y Rosa como personaje consistente (Soul ID / referencia de personaje) con las imágenes de `referencias/`. Para el Nieto y Pocha: generar **una** imagen base aprobada y usarla como referencia en todas sus tomas. Usar SIEMPRE las referencias de personaje + `frasco.jpg` en cada imagen.

## 5. Etiqueta del frasco (la IA deforma el texto)
1. Poner `frasco.jpg` como referencia en **cada** imagen.
2. Preferir el frasco **de tres cuartos o en la mano**, no la etiqueta de frente en primer plano.
3. Si la etiqueta sale ilegible o con letras raras en una toma donde se ve grande (V3-T3, V4-T3): **pegar la etiqueta real** en edición (tracking simple) o regenerar esa imagen.
4. Revisar en cada imagen: blanco + etiqueta negra + tapa blanca. Si no, se descarta.

## 6. Zona segura (9:16 y 4:5)
- Componer pensando en el **recorte 4:5 (720x900)**: caras, manos y frasco dentro de la franja central (desde ~190 px hasta ~1090 px de alto en el 9:16).
- **No poner nada importante en el 20 % inferior** (ahí van el texto y los botones de Reels) ni en el 10 % superior.
- Subtítulos a la altura del pecho, dentro de la franja central, para que sobrevivan al recorte 4:5.

## 7. Flujo de trabajo (por cada video)
1. **Imagen de cada toma** (Nano Banana u otro modelo de imagen con referencias): personajes + frasco + style key + product key + la escena.
2. **Voces aparte (opción principal):** generar cada línea con voz peruana (ElevenLabs u otro TTS con buen acento latino), una pista por línea.
3. **Imagen → video** de cada toma, 4-6 s, **con lip-sync a la pista de voz** de esa línea. Si se usa el audio nativo del modelo, comprobar el acento: si suena mexicano o español, rehacer con voz aparte.
4. **Revisar** cada clip: que diga exactamente la línea, que mueva la boca **solo** quien habla, y recortar palabras inventadas al final.
5. **Montaje:** cortar silencios; ~0,3 s de aire entre frases y ~0,85 s como máximo por toma de aire; un zoom-in corto (110 %) en saltos de corte; acelerar 10-12 % si se siente lento (sin cambiar el tono); subtítulos de 2-3 palabras (Arial Black, blanco con borde negro, palabra clave amarilla, a la altura del pecho); whoosh suave en los cortes; música alegre (ukelele) **con licencia libre**, muy baja (-20 a -24 dB bajo la voz).
6. **Exportar:** `nombre_9x16.mp4` (720x1280) y `nombre_4x5.mp4` (recorte centrado 720x900).

---

## 8. GUIONES

> En cada prompt de **video** añadir al final la línea de "quién habla" tal como aparece en la columna *Lip-sync*.

### V3 · "Regalo de Navidad" (~20 s) — ⚠️ PRIORIDAD 1 — ángulo: regalo de fin de año
Escenario: Nochebuena en la sala, mesa con panetón, chocolate caliente, arbolito con luces, papel de regalo roto.

| # | Imagen (prompt EN) | Acción del video | Lip-sync | Diálogo (ES) |
|---|---|---|---|---|
| 1 | Medium shot: Doña Chela sitting at the Christmas table holds up a plain grey knitted scarf she just unwrapped, bored unimpressed face, one eyebrow raised; torn wrapping paper, panettone and hot chocolate on the table, Christmas tree with lights behind | Levanta la chalina, aburrida | Only Chela speaks | **Chela:** "¿Otra chalina, hijita? Ya tengo veinte." |
| 2 | Medium two-shot: Rosa standing next to Chela hands her a small red gift box with a confident smile; Chela looks at the box, curious, mouth closed | Rosa le pasa la cajita | Only Rosa speaks, Chela listens silently | **Rosa:** "Esta es la buena, suegra." |
| 3 | Medium shot: Chela lifts the small WHITE bottle with BLACK label out of the open red box with both hands, eyes wide behind her round glasses, huge delighted smile | Abre y se emociona | Only Chela speaks | **Chela:** "¡Mi comino negro etíope!" |
| 4 | Medium two-shot: the 8-year-old grandson in a red Christmas sweater reaches for the bottle; Chela pulls the WHITE bottle with BLACK label against her chest with a stern funny look; grandson's mouth closed, surprised | Le aparta la mano al nieto | Only Chela speaks, grandson silent | **Chela:** "Eso es mío. No se toca." |
| 5 | Wide shot: Rosa in the foreground (medium framing, not close-up) looking at camera with an amused knowing smile, thumb pointing back; Chela in the background cradling the WHITE bottle with BLACK label like a treasure, mouth closed | Rosa a cámara | Only Rosa speaks, Chela silent | **Rosa:** "El único regalo que no quiso cambiar." |

### V2 · "El motorizado" (~20 s) — objeción: ¿es original?
Escenario: puerta de la casa, de día, moto estacionada afuera.

| # | Imagen (prompt EN) | Acción del video | Lip-sync | Diálogo (ES) |
|---|---|---|---|---|
| 1 | Medium shot: Doña Chela at her open front door inspecting a sealed small WHITE bottle with BLACK label through a big magnifying glass, suspicious face; young delivery courier with black helmet waiting behind her with his motorcycle, mouth closed | Chela acerca la lupa al frasco | Only Chela speaks, courier silent | **Chela:** "A ver, joven. ¿Esto es original?" |
| 2 | Medium two-shot at the door: the courier holds out the sealed WHITE bottle with BLACK label, pointing at the sealed cap, polite smile; Chela leans in with the magnifying glass, eyebrow raised, mouth closed | El motorizado señala el sello | Only the courier speaks, Chela silent | **Motorizado:** "Sellado, señora, con su lote." ⚠️ |
| 3 | Medium shot: Chela holding the WHITE bottle with BLACK label close to her nose, squinting, very suspicious; courier behind, mouth closed | **0-1 s:** huele el frasco en silencio · **1 s en adelante:** baja el frasco y habla, entrecerrando los ojos | Only Chela speaks (after sniffing) | **Chela:** "¿Y por qué llegó tan rapidito?" |
| 4 | Medium shot (waist up) of the courier at the door looking at camera, tired deadpan face, helmet on, holding his phone; Chela partly visible at the edge of frame, mouth closed | Suspira, mira a cámara | Only the courier speaks | **Motorizado:** "Señora… es la cuarta vez que me pregunta lo mismo." |
| 5 | Medium shot: Chela at the door hugging the WHITE bottle with BLACK label to her chest, proud mischievous smile; courier shaking his head in the background, mouth closed | Sonríe pícara | Only Chela speaks, courier silent | **Chela:** "Y la cuarta vez que lo pido, pues." |

> ⚠️ **Nota V2-T2:** usar *"Sellado, señora, con su lote."* **solo si el producto real trae sello de seguridad y número de lote visibles.** Si no, reemplazar por: **"Viene sellado, señora. Mírelo."**

### V4 · "La comadre" (~22 s) — prueba social / boca a boca
Escenario: la cocina de día (igual a `chela_y_rosa_cocina.jpg`).

| # | Imagen (prompt EN) | Acción del video | Lip-sync | Diálogo (ES) |
|---|---|---|---|---|
| 1 | Medium-wide shot: Doña Pocha enters through the kitchen door pointing excitedly at the small WHITE bottle with BLACK label on the wooden table, nosy face; Chela sitting at the table caught off guard, mouth closed | Pocha señala el frasco | Only Pocha speaks, Chela silent | **Pocha:** "¡Chela! ¿Y ese frasquito?" |
| 2 | Medium two-shot: Chela hides the WHITE bottle behind her back, looking away with a fake innocent smile; Pocha leans in, suspicious, mouth closed | Lo esconde y mira para otro lado, fingiendo inocencia | Only Chela speaks, Pocha silent | **Chela:** "Nada, nada… cosas de la Rosa." |
| 3 | Medium shot: Pocha holding the WHITE bottle with BLACK label, reading the label through reading glasses on the tip of her nose, impressed raised eyebrows; Chela beside her, annoyed, mouth closed | Lee la etiqueta | Only Pocha speaks, Chela silent | **Pocha:** "Comino negro etíope… ¡Con razón no lo sueltas!" |
| 4 | Medium two-shot: Pocha sneakily slips the WHITE bottle into her big handbag; Chela grabs her wrist, outraged; Pocha frozen with a guilty face, mouth closed | Chela la ataja | Only Chela speaks, Pocha silent | **Chela:** "¡Oye! Ese es mío. Pídete el tuyo." |
| 5 | Wide shot: Rosa in the foreground (medium framing, not close-up) looking at camera, resigned amused smile, holding her phone; behind her the two grandmas play tug-of-war with the WHITE bottle, mouths closed | Rosa a cámara | Only Rosa speaks, grandmas silent | **Rosa:** "Ya van tres comadres que me piden el numerito." |

---

## 9. Voces (opción principal: generarlas aparte)
- **Chela:** mujer mayor peruana, cálida, algo pícara/desconfiada.
- **Rosa:** mujer joven, tono tranquilo e irónico.
- **Pocha:** mujer mayor, chismosa, más aguda y rápida.
- **Motorizado:** hombre joven, cansado, paciente.
- Acento **peruano** (o latino neutro si no hay peruano). **Nunca** español de España ni mexicano marcado. Con emoción y ritmo, sin pausas largas.
- Usar **la misma voz** para cada personaje en los 3 videos (Chela y Rosa salen en varios).

## 10. Control de calidad antes de entregar
- [ ] Mismo personaje (cara, ropa, lentes, chal) en todas las tomas y en los 3 videos.
- [ ] Frasco **blanco con etiqueta negra y tapa blanca** en todas las tomas; etiqueta legible o reemplazada.
- [ ] En cada toma mueve la boca **solo** quien habla.
- [ ] Transcribir el audio final: dice exactamente el guion, sin palabras extra.
- [ ] Acento peruano/latino; ni España ni México.
- [ ] Sin silencios mayores a ~0,4 s entre frases.
- [ ] Sin cierre de WhatsApp, sin precios, sin "compra".
- [ ] Sin promesas de salud, ni siquiera implícitas.
- [ ] V2-T2: la línea del lote solo si el producto real tiene sello y lote.
- [ ] Música con licencia, por debajo de la voz.
- [ ] Caras, frasco y subtítulos dentro de la zona segura; el 4:5 no corta nada importante.
- [ ] Duración 18-25 s. Exportado 9:16 y 4:5.

## 11. Fuera del video (para quien sube los anuncios)
- El producto debe tener **registro sanitario** vigente.
- Segmentación **18+**.
- Si Meta rechaza V4, probar primero cambiando el remate de Rosa (*"el numerito"*) antes de tocar otra cosa.
