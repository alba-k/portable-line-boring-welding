# Qué falta, cómo mejorarlo y sugerencias

Actualizado: 26-10-2026 · Claude. Complementa `PLAN-RECUPERACION.md` (fechas) y `00-notas/MEJORAS.md` (lo ya aplicado).

## 1. Estado del informe por sección

| Sección | Estado | Qué falta | Quién |
|---|---|---|---|
| 00 Resumen | Borrador completo | Completar las 4 cifras `[XX]` (masa, FS, flecha, módulo impreso) | Claude, al tener resultados |
| 01 Introducción | Pulida (otro hilo) | Revisión final al cerrar CAD/FEA | Claude |
| 02 Antecedentes | Pulida (otro hilo) | AWS D14 ya verificado (26-10): D14.0:2024 reemplaza a D14.1/D14.3/D14.4 y su "repair" es reparar defectos de soldadura, así que se mantiene como "referencia de calidad". Cambiar `intro-AWSD14.3-2019` por `busqext-AWSD14.0-2024` y "barreno" por "alojamiento" | Hilo de pulido |
| 03 Problemática | Lista | — | — |
| 04 Objetivos | Lista | — | — |
| 05 Necesidades | Lista salvo un dato | **Voltaje: 7 de 8 o 6 de 8** (las dos tablas no coinciden). Revisen la encuesta original | Ustedes |
| 06 Descomposición funcional | Sin cambios | Nada obligatorio | — |
| 07 Búsqueda externa | Reforzada (26-10, v2): patentes, 7 equipos con datos, trabajos académicos, foro técnico, normas | Nada obligatorio. El rango Ø45–600 de Maucotools se reemplazó por los datos verificados del LBM250 | — |
| 08 Búsqueda interna | Rehecha (26-10): 30 alternativas argumentadas | **Generar las 30 ilustraciones con Gemini** usando `1-paper/00-notas/propuestas/08/PROMPTS-GEMINI.md` y guardarlas como `alt-sN-M.png` | Ustedes |
| 09 Exploración | Corregida (P1: 5) | Opcional: croquis a mano alzada de los conceptos A–D | Ustedes o Claude |
| 10 Filtrado | Mejorado (P1: 7) | — | — |
| 11 Evaluación | Corregida (P1: 5) | Revisar las importancias de durabilidad y manufactura (3/5), que son criterio de diseño | Ustedes |
| 12 Diseño CAD | Borrador de texto | **10 capturas de SolidWorks** (recuadros "Figura pendiente") y ajustar cotas si cambian | Ustedes |
| 13 FEA | Borrador de texto | **Correr estudios 1 y 2**, capturas y valores `[XX]` | Ustedes corren, Claude interpreta |
| 14 Planos | Estructura | Carimbo, 13 planos y anexarlos | Ustedes (Claude prepara el carimbo) |
| 15 Conclusiones | Borradores 1–5 | Completar `[XX]` de las conclusiones 3–5 | Claude |
| Formato general | Compila sin errores | Revisión ortográfica final; versión v02 con `compilar-y-guardar-version.bat` | Claude + ustedes |

## 2. Lo que solo pueden hacer ustedes (en orden de urgencia)

1. **Modelar las piezas de A–D en SolidWorks** siguiendo `2-solidworks/00-notas/ESPECIFICACION-MODULOS.md`, con croquis totalmente definidos (en negro), material y color. Es lo más atrasado y lo que más pesa en la rúbrica: piezas 15 + 25, ensamble 15 + 25.
2. **Ensamble preliminar** con las relaciones de §6 de la especificación (hito 04/11).
3. Tomar las **capturas** con fondo blanco y nombrarlas como las figuras de la Sección 12 (`modulo-a.png`, `modulo-b.png`, etc.) dentro de `12-diseno-cad/recursos/`. Yo las inserto.
4. Confirmar con el docente **qué módulo imprimir** (propongo el D, avance axial).
5. Correr **FEA-1 y FEA-2** según `2-solidworks/analisis-fea/CASOS-DE-CARGA.md` §5 y pasarme las imágenes y los valores.
6. Responder el dato de voltaje de la encuesta (Maucotools y AWS D14 ya quedaron resueltos el 26-10).

## 3. Sugerencias técnicas (con su justificación)

| # | Sugerencia | Por qué | Impacto si no se hace |
|---|---|---|---|
| 1 | **Barra de referencia L800** y no L1000 | Con la L1000 la máquina pesa 36,3 kg y excede la especificación de 35 kg; la L800 cubre luces de hasta ≈400 mm y da 34,8 kg | El docente puede observar que no se cumple una especificación propia |
| 2 | Dar el **desbaste solo cerca de los soportes** y el acabado en el centro | La flecha en el centro de una luz de 600 mm es de 160 µm, cuatro veces la tolerancia IT7 | Mal resultado de precisión si se pregunta en la defensa |
| 3 | Usar la **barra como pieza representativa del FEA** | Permite comparar con el cálculo manual (22,5 µm) y demostrar que el modelo es válido; la rúbrica pide "resultados interpretados" | Un FEA sin validación es más difícil de defender |
| 4 | **No modelar en detalle los componentes comerciales** (motor, rótula, reductor): descargarlos de los catálogos del fabricante | La rúbrica excluye las piezas prediseñadas; el tiempo debe ir a las 12 piezas propias | Se pierde tiempo sin sumar puntos |
| 5 | Mantener el **gabinete fuera de la máquina** | Ahorra 6,8 kg en el conjunto montado y aleja al operario del arco (UNE-EN ISO 12100) | Se excede la masa |
| 6 | **Citar una fuente de k_c** (Kalpakjian ya está en la bibliografía; conviene verificar la página) | Los casos de carga dependen de ese valor | Observación de "falta fundamentar" |
| 7 | Para el **prototipo**, imprimir el carro D a escala 1:1 con un NEMA 17 y un tramo de varilla de Ø35 | Demuestra la sincronización rotación-avance, que es lo que pide el objetivo 5 | — |
| 8 | Revisar si conviene **subir la portabilidad del AD a 4/5** | La fuente de soldadura ya está en el sitio para el recargue, así que puntear los patines no agrega equipos | Ninguno: AD ya gana; es opcional |

## 4. Riesgos

- **Tiempo de modelado:** 4 módulos en 7 días para 2 personas. Si se atrasa, prioricen B (barra, collar, portacuchilla) y A (soportes), porque son las piezas del FEA.
- **Colector rotativo:** no es común en el mercado local; para el informe basta con modelarlo como componente comercial.
- **Referencias nuevas** (Kalpakjian 2014, Budynas 2019 y las normas ISO): sus datos bibliográficos son correctos según mi conocimiento, pero no las verifiqué en línea esta vez. Conviene agregarlas a `1-paper/referencias/README.md`.

## 5. Revisión completa del informe (26-10-2026, hilo "Revisar el informe completo y reforzar búsqueda externa")

Hallazgos que requieren una decisión o un dato de ustedes, en orden de importancia:

| # | Hallazgo | Propuesta | Decide |
|---|---|---|---|
| 1 | **TIG frente a MIG en el recargue.** La encuesta dice GTAW (5 de 8) y el módulo E usa antorcha TIG, pero todos los equipos comerciales de recargue (CLIMAX BW3000, York 830, Sir Meccanica, Maucotools) y el estudio de Torims usan MIG con alambre continuo. Con TIG hace falta un **alimentador de alambre frío** que hoy no figura en el módulo E ni en el BOM. | Opción A: mantener TIG y agregar alimentador de alambre frío (más piezas y control). Opción B: adoptar GMAW como proceso principal y TIG como opcional (coherente con el mercado; la encuesta lo justifica como "GMAW opcional"). Recomiendo **B**. | Ustedes |
| 2 | **Espesor máximo de recargue sin especificar.** Técnicos de reparación recomiendan no recargar más de 6,4 mm en el radio (foro citado en 07). | Agregar la especificación "espesor de recargue ≤ 6 mm por lado" a la Tabla de especificaciones. | Ustedes |
| 3 | Voltaje: 6 de 8 o 7 de 8 técnicos (Secciones 05 y 15). | Revisar la encuesta original. | Ustedes |
| 4 | La Sección 14 dice "Los planos completos se incluyen en el Anexo", pero el informe no tiene anexo. | Agregar `\appendix` con los PDF de los planos cuando existan. | Claude, cuando estén los planos |
| 5 | Terminología mixta: título y carpeta dicen "mandriladora/mandrilado"; el texto dice "mandrinado/mandrinar". | Elegir un término (sugiero "mandrinado", el más usado en el texto y en los catálogos en español) y unificar. | Ustedes |
| 6 | El problema decía que los equipos importados son "de alto costo", sin una cifra que lo respalde. | Se cambió a "de fabricación extranjera" con los costos de importación de los antecedentes. Si quieren la cifra, pidan una cotización a Aemaq & Coppola (distribuidor de Maucotools) o a CLIMAX. | Ustedes (opcional) |
| 7 | Los artículos de Torims *et al.* (2011) traen valores medidos de rugosidad y tolerancia, pero el PDF completo no fue accesible desde aquí. | Si lo consiguen con el DOI 10.4028/www.scientific.net/AMM.87.113, se pueden agregar sus cifras a la Sección 07 y a la discusión de resultados. | Ustedes |
| 8 | Las tablas de las secciones 09 y 10 se salen del margen entre 15 y 27 pt; la figura de la combinación general (09) tiene texto pequeño. | Reducir la letra de las tablas y girar la figura a horizontal o regenerarla con letra más grande. | Claude |
| 9 | Validación con expertos. No hay otra IA ni expertos disponibles en este entorno. | Enviar la Tabla de especificaciones y la Tabla 3 de la Sección 07 a 2 o 3 de los técnicos encuestados para que confirmen los valores; esa respuesta se puede citar como validación. | Ustedes |
