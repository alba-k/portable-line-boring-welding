# Prompts para rehacer ilustraciones · Sección 8 (04-11-2026)

Ilustraciones que cambian por la revisión con el video TDG50:

| Alternativa | Archivo | Prioridad | Motivo |
|---|---|---|---|
| S1.5 Fijación temporal por soldadura | `alt-s1-5.png` | **Obligatoria** | La imagen vieja mostraba patines y placa con ranuras. Hoy el PDF tiene un recuadro "Ilustración pendiente" |
| S3.2 Cuchilla en alojamiento transversal | `alt-s3-2.png` | Recomendada | La imagen actual (bloque sobre la barra) sigue siendo válida, pero la del video es la cuchilla en un agujero de la propia barra, ajustada con calibre |

Guarda cada imagen en `1-paper/08-busqueda-interna/recursos/` con el nombre exacto. Avísale a Claude para recompilar (y, en S3.2, para actualizar el pie de figura).

---

## Paso 0 · Mensaje inicial (si abres un chat nuevo de Gemini)

Pega primero el **mensaje inicial** de `PROMPTS-GEMINI-CHAT.md` (mismo estilo de las 30 ilustraciones: croquis a mano alzada, tinta negra, un solo color de acento, fondo blanco, sin texto, números en círculos, formato 4:3). Si sigues en el chat donde hiciste las otras, no hace falta.

---

## S1.5 · Fijación temporal por soldadura → `alt-s1-5.png`

**Adjunta a Gemini (en este orden):**
1. `referencias-s1/esquema-s1-5.png`: esquema con las dos vistas y la numeración.
2. `referencias-s1/ref-s1-5-soporte-soldado.jpg`: foto del video (minuto 1:41), solo como referencia de forma.

**Prompt:**
```
Te adjunto un esquema técnico y una foto de referencia. Dibuja UNA sola ilustración en vista isométrica, con el estilo de croquis acordado, que represente lo mismo que el esquema. No copies ningún texto del esquema ni de la foto.

Escena: la oreja (pieza de trabajo en gris claro, placa gruesa de unos 40 mm con el extremo redondeado y un agujero pasante de unos 80 mm). Frente a su cara lateral, separado unos 60 mm, hay un soporte compacto de acero que aloja un rodamiento de brida cuadrada de cuatro tornillos, concéntrico con el agujero. Una barra cilíndrica larga de unos 35 mm pasa por el rodamiento y por el agujero de la oreja. Del soporte salen tres brazos repartidos alrededor del eje (arriba, abajo a la izquierda y abajo a la derecha); cada brazo tiene un espárrago roscado con una tuerca de ajuste y termina en un pie plano apoyado en la cara de la oreja, alrededor del agujero. Cada pie está unido a la oreja con un cordón corto de soldadura de punteado, dibujado con su textura ondulada.

Color de acento: naranja, solo para el soporte con el rodamiento. Todo lo demás en negro y gris.
Numeración (círculos pequeños con línea guía): 1 oreja, 2 soporte con rodamiento, 3 brazos con espárrago, 4 cordones de punteado en los pies, 5 barra.
```

**Debe cumplir:**
- [ ] Vista isométrica, croquis a mano alzada, fondo blanco.
- [ ] **Tres brazos** con espárrago y tuerca, separados de la oreja (no un soporte pegado a la cara).
- [ ] Los **pies de los brazos** tocan la cara de la oreja y tienen **cordón de soldadura** visible.
- [ ] El **rodamiento de brida** con sus cuatro tornillos, centrado con el agujero.
- [ ] La **barra** atraviesa el rodamiento y el agujero de la oreja, en línea recta.
- [ ] Solo el soporte en **naranja**; el resto en negro y gris.
- [ ] Números del 1 al 5 en círculos, **sin ningún texto**.

**No debe aparecer:** patines rectangulares, placa con ranuras, imanes, personas, marcas ni letras.

---

## S3.2 · Cuchilla en alojamiento transversal → `alt-s3-2.png` (opcional)

**Adjunta a Gemini:**
1. `referencias-s3/esquema-s3-2.png`: esquema con la barra, la cuchilla y el calibre.

**Prompt:**
```
Te adjunto un esquema técnico. Dibuja UNA sola ilustración en vista isométrica, con el estilo de croquis acordado, que represente lo mismo que el esquema. No copies ningún texto del esquema.

Escena: la oreja (gris claro) dibujada en corte a un cuarto para ver el interior de su agujero. Por el agujero pasa una barra cilíndrica larga de unos 35 mm. La barra tiene un agujero transversal de sección cuadrada, perpendicular al eje, por el que entra una cuchilla de torno de sección cuadrada; la punta de la cuchilla sobresale de la barra hacia la pared del agujero. Un tornillo de fijación, que entra por la superficie de la barra junto al agujero, aprieta la cuchilla. Fuera de la oreja, en primer plano, un calibre de mano con pantalla pequeña apoyado entre la punta de la cuchilla y el lado opuesto de la barra, midiendo cuánto sobresale.

Color de acento: azul, solo para la cuchilla. Todo lo demás en negro y gris.
Numeración (círculos pequeños con línea guía): 1 barra, 2 agujero transversal, 3 cuchilla, 4 tornillo de fijación, 5 calibre.
```

**Debe cumplir:**
- [ ] La cuchilla entra en un **agujero de la propia barra** (no en un bloque montado encima).
- [ ] La cuchilla queda **perpendicular** al eje de la barra y su punta **sobresale** hacia la pared del agujero.
- [ ] Se ve el **tornillo** que la fija.
- [ ] Aparece el **calibre** midiendo la salida de la cuchilla.
- [ ] Oreja en corte para ver el interior del agujero.
- [ ] Solo la cuchilla en **azul**; números del 1 al 5, **sin texto**.

**Si la usas, el pie de figura cambia a:** "(1) barra, (2) agujero transversal, (3) cuchilla, (4) tornillo de fijación y (5) calibre." (Claude lo actualiza al recompilar.)

---

## Si Gemini se equivoca
- Sale texto en la imagen → "repite sin texto, solo los números en círculos".
- Copia la foto en lugar de dibujar → "dibújalo como croquis a mano alzada, no como foto".
- Pierde un elemento → "falta el elemento N del esquema; agrégalo sin cambiar lo demás".
