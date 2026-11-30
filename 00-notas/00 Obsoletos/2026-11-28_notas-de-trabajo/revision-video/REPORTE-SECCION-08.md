# Reporte de corrección · Sección 8, Búsqueda interna

*04-11-2026 · Revisión frente al video TDG50 y las decisiones tomadas (dos motores, soporte con brazos soldados, centrador rápido, antorcha de alambre continuo).*

Archivo corregido: `1-paper/08-busqueda-interna/busqueda-interna.txt`. Vista previa recompilada y `Mandriladora_resaltado.pdf` actualizados en esta carpeta (en verde lo corregido, en amarillo lo pendiente).

## Cambios de texto

| Punto | Dónde | Antes | Ahora |
|---|---|---|---|
| R4 | 8.1, introducción | No decía cómo se centra la barra | Agrega que la barra se centra antes de fijar los soportes, con un centrador rápido que se retira después; las alternativas solo deben conservar esa posición |
| R3 | S1.5 Fijación temporal por soldadura | Cuatro patines soldados y placa portarrodamiento con ranuras | Soporte con rodamiento de brida y brazos con espárragos regulables, cuyos pies se puntean a la oreja con la barra ya centrada; los pies se cortan al terminar |
| R1 | 8.2, introducción | Solo hablaba del giro | Aclara que el avance se resuelve con un husillo y un motor propio, y que las alternativas de S2 son para el giro |
| R10 | S2.2 Motorreductor eléctrico monofásico | Motorreductor conectado a la red, sin ubicación | Motorreductor en el extremo de la barra, como la unidad motriz de la TDG50 (Figura 10); para regular la velocidad hace falta un motor trifásico con variador o cambiar la reducción |
| R6 | S3.2 Bloque con asiento transversal ranurado | Ranura en un bloque montado sobre la barra | Alojamiento en la propia barra o en un bloque; posición de la cuchilla ajustada con calibre, como en la TDG50 |
| R8 | S5.4 Microcontrolador | "encendido por alta frecuencia de la soldadura TIG" | "encendido del arco" |

Los títulos de las 30 alternativas no cambiaron, así que las Secciones 9 a 11 siguen siendo coherentes con la 8.

## Figuras

| Figura | Estado | Motivo |
|---|---|---|
| Figura 15 (S1.5) | **Pendiente: regenerar en Gemini** | Mostraba patines y placa con ranuras. La imagen vieja se movió a `_to_delete/s08-alt-s1-5-patines/`; en el PDF aparece un recuadro con el prompt nuevo |
| Figura de S2.2 | Sin cambio | Ya muestra el motorreductor en el extremo de la barra |
| Figura de S3.2 | Sin cambio | Muestra la variante de bloque, que sigue descrita en el texto |
| Resto (27 figuras) | Sin cambio | No contradicen la nueva dirección |

### Cómo rehacer la Figura 15
1. Abre `1-paper/00-notas/propuestas/08/PROMPTS-GEMINI-CHAT.md`, apartado **S1.5** (marcado "REHACER 04-11-2026").
2. En Gemini, pega el mensaje inicial y luego ese prompt. Adjunta como referencia `referencias-s1/ref-s1-5-soporte-soldado.jpg` (fotograma del video, minuto 1:41).
3. Guarda la imagen como `1-paper/08-busqueda-interna/recursos/alt-s1-5.png`. Al recompilar, el recuadro se reemplaza solo.

## Pendientes que no son de la Sección 8
- Sección 9 a 11: el concepto AD sigue eligiendo correa dentada, brida rígida y patines (R13).
- Sección 12: rehacer los módulos con la nueva arquitectura.
