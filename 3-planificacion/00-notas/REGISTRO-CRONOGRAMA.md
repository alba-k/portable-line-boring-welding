# Registro de cambios del cronograma

Cronograma: https://claude.ai/artifact/2b4WAJL5J161J4YnYhmkBP (base de datos en línea; **manda la base**). `../cronograma/cronograma-datos.json` es una copia local que se sincroniza en cada cambio.

Regla: **C** = lo que Claude reporta con un archivo que lo prueba; **Revisado** = lo que confirma Mauri (Yeison), y ese es el que manda. Claude nunca cambia "Revisado". Sin un archivo que lo respalde, C va en 0 %.

## 01-11-2026 · Publicación nueva y revisión del avance real (Claude)

- Se publicó el cronograma como artefacto nuevo, con el mismo HTML y los mismos colores (Mauri morado, Julio turquesa, ambos gris). Se cargaron las 8 fases, 4 hitos, 32 actividades, 10 entregables y 24 registros de historial de `cronograma-datos.json`. El enlace viejo (`4GAodZmQWr2Qh4jfRMdxkY`) se reemplazó en README.md y PLAN-RECUPERACION.md.
- Se revisaron los archivos de la carpeta y se escribió el C de cada actividad. Criterio: las actividades de SolidWorks solo cuentan con un archivo .SLDPRT, .SLDASM o .SLDDRW; las especificaciones en Markdown son preparación y no suman. Por eso bajaron 2.2, 3.1–3.7, 4.1 y 5.2.

| Act. | Resp. | C antes | C ahora | Archivo que lo prueba / motivo |
|---|---|---:|---:|---|
| 1.1 | Ambos | 100 % | **100 %** | Prueba: 3-planificacion/00-notas/PENDIENTES-Y-MEJORAS.md §1 (estado por sección frente a la rúbrica) y 3-planificacion/rubrica/estado.csv. |
| 1.2 | Mauri | 100 % | **100 %** | Prueba: 1-paper/03-problema/problema.txt, completo y sin marcas pendientes. |
| 1.3 | Julio | 90 % | **90 %** | Prueba: 1-paper/04-objetivos/objetivos.txt completo; 1-paper/00-resumen/resumen.txt en borrador con 2 cifras [XX] (masa y FEA). |
| 1.4 | Mauri | 100 % | **100 %** | Prueba: 1-paper/09-exploracion-sistematica/exploracion-sistematica.txt con sus 6 figuras en recursos/. |
| 1.5 | Julio | 90 % | **60 %** | Prueba: 1-paper/08-busqueda-interna/busqueda-interna.txt (30 alternativas con texto) y 1-paper/10-filtrado-conceptos/filtrado-conceptos.txt (Modelos A–D descritos). Faltan los esquemas: 0 de 30 imágenes alt-sN-M.png y Modelos A–D sin croquis. Criterio: texto 60 %, esquemas 40 %. |
| 1.6 | Ambos | 100 % | **100 %** | Prueba: 1-paper/10-filtrado-conceptos/filtrado-conceptos.txt (matriz de filtrado y recombinación) y 1-paper/11-evaluacion-seleccion/evaluacion-seleccion.txt (ponderación, matriz, sensibilidad y selección). |
| 2.1 | Ambos | 100 % | **100 %** | Prueba: 2-solidworks/00-notas/BOM.csv (45 ítems con material, cotas, masa, color y configuraciones). |
| 2.2 | Mauri | 50 % | **0 %** | Sin archivo de SolidWorks del croquis maestro (2-solidworks/ no tiene .SLDPRT ni .SLDASM). 2-solidworks/00-notas/ESPECIFICACION-MODULOS.md es preparación y no cuenta como croquis. |
| 3.1 | Julio | 10 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. La especificación del módulo A (ESPECIFICACION-MODULOS.md §3) es preparación, no modelo. |
| 3.2 | Mauri | 10 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. La especificación del módulo B (ESPECIFICACION-MODULOS.md §3) es preparación, no modelo. |
| 3.3 | Julio | 10 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. La especificación del módulo C (ESPECIFICACION-MODULOS.md §3) es preparación, no modelo. |
| 3.4 | Mauri | 10 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. La especificación del módulo D (ESPECIFICACION-MODULOS.md §3) es preparación, no modelo. |
| 3.5 | Ambos | 10 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. Solo hay especificación preliminar del módulo E. |
| 3.6 | Ambos | 10 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. Las configuraciones están descritas en BOM.csv, pero no creadas. |
| 3.7 | Julio | 30 % | **0 %** | Sin archivo de SolidWorks: 2-solidworks/piezas/ está vacía. Materiales, colores y presupuesto de masa definidos en ESPECIFICACION-MODULOS.md §4–5, pero no asignados ni verificados en un modelo. |
| 4.1 | Ambos | 10 % | **0 %** | Sin archivo: 2-solidworks/ensambles/ está vacía. Las relaciones de posición están escritas en ESPECIFICACION-MODULOS.md §6 (preparación). |
| 4.2 | Ambos | 0 % | **0 %** | Sin archivo que lo respalde. |
| 4.3 | Mauri | 0 % | **0 %** | Sin archivo que lo respalde. |
| 5.1 | Julio | 100 % | **90 %** | Prueba: 2-solidworks/analisis-fea/CASOS-DE-CARGA.md §1–5 y casos_de_carga.py. Falta (§6): citar k_c y las proporciones F_r/F_c y F_a/F_c, y la masa real del motor y del reductor. |
| 5.2 | Ambos | 10 % | **0 %** | Sin estudios FEA en 2-solidworks/analisis-fea/. El plan de CASOS-DE-CARGA.md §5 es preparación. |
| 5.3 | Ambos | 0 % | **0 %** | Sin archivo que lo respalde. |
| 6.1 | Mauri | 0 % | **0 %** | Sin plantilla de carimbo (.slddrt o .drwdot) en el proyecto. |
| 6.2 | Mauri | 0 % | **0 %** | Sin archivo que lo respalde: 1-paper/planos/ está vacía. |
| 6.3 | Ambos | 0 % | **0 %** | Sin archivo que lo respalde: 1-paper/planos/ está vacía. |
| 7.1 | Ambos | 10 % | **10 %** | Prueba: 3-planificacion/00-notas/PLAN-RECUPERACION.md propone imprimir el módulo D. Falta confirmarlo con el docente. |
| 7.2 | Julio | 0 % | **0 %** | Sin archivo que lo respalde. |
| 7.3 | Julio | 0 % | **0 %** | Sin archivo que lo respalde. |
| 7.4 | Ambos | 0 % | **0 %** | Sin archivo que lo respalde. |
| 8.1 | Ambos | 40 % | **40 %** | Prueba: 1-paper/12-diseno-cad, 13-analisis-fea (5 [XX]) y 14-planos, en borrador: sin figuras, sin resultados FEA y sin planos anexos. |
| 8.2 | Ambos | 50 % | **50 %** | Prueba: 1-paper/15-conclusiones-recomendaciones/conclusiones-recomendaciones.txt con 4 cifras [XX] pendientes. |
| 8.3 | Julio | 40 % | **40 %** | Prueba: 1-paper/Mandriladora.log del 26-10 (MiKTeX): 63 páginas, sin errores; rutas verificadas tras la reorganización del 01-11. Falta la revisión ortográfica final y las decisiones de 1-paper/00-notas/sugerencias/05. |
| 8.4 | Ambos | 0 % | **0 %** | Sin archivo que lo respalde. |

## 01-11-2026, 22:10 · Imágenes de la búsqueda interna (Claude)

| Act. | Resp. | C antes | C ahora | Archivo que lo prueba / motivo |
|---|---|---:|---:|---|
| 1.5 | Julio | 60 % | **65 %** | 4 de 30 ilustraciones en `1-paper/08-busqueda-interna/recursos/` (alt-s1-1, s1-2, s1-4, s1-5): sin texto y con numeración correcta. En s1-1, s1-2 y s1-5 la barra no pasa por el agujero de la oreja; conviene rehacerlas. Criterio: 60 % + 40 % × 4/30. |

## 02-11-2026, 13:33 · Revisión con Mauri (pedido de Mauri)

| Act. | Resp. | C | Revisado | Nota |
|---|---|---:|---:|---|
| 1.2 | Mauri | 100 % | **100 %** (antes 5 %) | Problemática corregida el 02-11: un párrafo de 3 oraciones con Lancaster 1986 y Kou 2020; sin pregunta de investigación. P1: 10/10. |
| 1.3 | Julio | 90 % | **90 %** (antes 0 %) | Objetivos corregidos el 02-11: general + 6 específicos por etapa con valores. Falta el resumen con las cifras [XX] (masa y FEA). |

- Historial: dos registros de tipo "revision" ("Revisado con Mauri el 02-11").
- Entregable e3-6: ahora dice "…respondan los **6** objetivos…" (antes 5).
- No se cambió ninguna otra actividad.

## 02-11-2026, 15:11 · Actividad nueva 1.7 (pedido de Mauri)

| Act. | Resp. | Fechas | C | Revisado | Nota |
|---|---|---|---:|---:|---|
| 1.7 | Ambos | 02-11 | 100 % | **100 %** | Pulir necesidades del cliente y especificaciones objetivo (Sección 5): datos del CSV de la encuesta, 2 gráficos pgfplots, 8 necesidades y 14 especificaciones con citas ISO 11228-1 y Mott 2018, GMAW. Prueba: `1-paper/05-necesidades-especificaciones/`. |

- Historial: un registro "claude" y uno "revision" (02-11).
- No se cambió ninguna otra actividad.

## 02-11-2026, 16:15 · Actividades nuevas 1.8 y 1.9 (pedido de Mauri)

| Act. | Resp. | Fechas | C | Revisado | Nota |
|---|---|---|---:|---:|---|
| 1.8 | Ambos | 02-11 | 100 % | **100 %** | Descomposición funcional corregida (Sección 6): caja negra "Reacondicionar alojamiento desgastado" con fuente MIG externa, subfunciones S1–S5 y procesos P con GMAW, diagramas TikZ. Prueba: `1-paper/06-descomposicion-funcional/`. |
| 1.9 | Ambos | 02-11 | 100 % | **100 %** | Búsqueda externa revisada (Sección 7): fecha de consulta general; la pasada de acabado cita el caso C3 y la fuente de 0,25 mm. Prueba: `1-paper/07-busqueda-externa/busqueda-externa.txt`. |

- Historial: para cada una, un registro "claude" y uno "revision" (02-11).
- No se cambió ninguna otra actividad.

## 03-11-2026, 11:30 · Sección 8: 30/30 ilustraciones (pedido de Mauri)

| Act. | Resp. | C antes | C ahora | Revisado | Nota |
|---|---|---:|---:|---:|---|
| 1.5 | Julio | 65 % | **100 %** | 0 % (sin cambio; lo marca Mauri) | 30/30 imágenes `alt-s1-1` a `alt-s5-6` en `1-paper/08-busqueda-interna/recursos/` (comprobado: 30 archivos). Criterio 60 % + 40 % × 30/30. |
| 1.10 (nueva) | Mauri | — | **100 %** | **100 %** | Ilustrar las 30 alternativas (02 al 03-11), revisadas imagen por imagen. Pendiente menor: en S5.4 el texto todavía habla del encendido por alta frecuencia de la TIG; hay que ajustarlo a MIG. |

- Historial: registro "claude" en 1.10 ("Sección 8: 30/30 ilustraciones… insertadas en el informe") y otro en 1.5.
- Color: la 1.10 sale en el color de Mauri del cronograma (morado #7b3fe4, el del HTML confirmado el 01-11).
- No se cambió ninguna otra actividad.


## 15-11-2026, 14:50 · Columnas "A cargo", "Hizo" y "Completó" (pedido de Mauri)

- Nueva versión del artefacto (1794768648-5c5d). La columna "Resp." pasa a llamarse **A cargo** y se agregan **Hizo** (quién hizo el trabajo) y **Completó** (quién la cerró y la fecha).
- Campos nuevos en cada tarea de la base: `hechoPor`, `completadoPor` y `completadoEl` (Mauri, Julio, Ambos o vacío; fecha AAAA-MM-DD). Se editan en "Editar actividad"; el formulario "Agregar actividad" incluye "Hizo".
- Al llegar el Revisado al 100 %, `completadoEl` se llena con la fecha del día y, si `completadoPor` está vacío, toma el valor de `hechoPor`.
- Las actividades existentes quedan con esos campos vacíos (no hay datos de quién hizo cada una). Colores sin cambio: Mauri morado, Julio turquesa, Ambos gris.
- No se cambió ningún C ni ningún Revisado.
