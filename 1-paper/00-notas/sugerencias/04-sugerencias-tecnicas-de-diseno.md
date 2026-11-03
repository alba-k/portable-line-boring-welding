# 04 · Ocho sugerencias técnicas para el CAD y el FEA

**Estado:** 🟡 Abiertas · **Decide:** el equipo · **Fecha:** 26-10-2026
**Origen:** `3-planificacion/00-notas/PENDIENTES-Y-MEJORAS.md` §3 (cálculos en `2-solidworks/analisis-fea/casos_de_carga.py`)

| # | Sugerencia | Por qué | Si no se hace | Estado |
|---|---|---|---|---|
| 1 | **Barra de referencia L800**, no L1000 | Con la L1000 la máquina pesa 36,3 kg y excede la especificación propia de 35 kg; la L800 cubre luces de hasta ≈400 mm y da 34,8 kg. | El docente puede observar que no se cumple una especificación propia. | 🟡 Abierta |
| 2 | **Desbaste solo cerca de los soportes** y acabado en el centro | La flecha en el centro de una luz de 600 mm es de 160 µm, cuatro veces la tolerancia IT7. | Resultado de precisión difícil de defender. | 🟡 Abierta |
| 3 | **La barra como pieza representativa del FEA** | Permite comparar con el cálculo manual (22,5 µm) y demostrar que el modelo es válido; la rúbrica pide resultados interpretados. | Un FEA sin validación es más difícil de defender. | ✅ Ya está en el borrador de la Sección 13 (estudio 2) |
| 4 | **No modelar en detalle los componentes comerciales** (motor, rótula, reductor): bajarlos del catálogo del fabricante | La rúbrica excluye las piezas prediseñadas; el tiempo va a las 12 piezas propias. | Tiempo perdido sin sumar puntos. | 🟡 Abierta |
| 5 | **Gabinete de control fuera de la máquina** | Ahorra 6,8 kg en el conjunto montado y aleja al operario del arco (UNE-EN ISO 12100). | Se excede la masa. | ✅ Así está en la Sección 12 |
| 6 | **Citar una fuente de k_c** (presión específica de corte) | Los casos de carga dependen de ese valor. Kalpakjian ya está en la bibliografía; falta verificar la página. | Observación de "falta fundamentar". | 🟡 Abierta |
| 7 | **Prototipo:** imprimir el carro D a escala 1:1 con un NEMA 17 y un tramo de varilla de Ø35 | Demuestra la sincronización rotación-avance que pide el objetivo 5. Hay que confirmar con el docente qué módulo imprimir. | — | 🟡 Abierta |
| 8 | Revisar si conviene **subir la portabilidad del AD a 4/5** | La fuente de soldadura ya está en el sitio para el recargue, así que puntear los patines no agrega equipos. | Ninguno: AD ya gana; es opcional. | 🟡 Abierta |

## Riesgos asociados
- **Tiempo de modelado:** 4 módulos en 7 días para 2 personas. Si se atrasa, priorizar B (barra, collar, portacuchilla) y A (soportes), que son las piezas del FEA.
- **Referencias nuevas** (Kalpakjian 2014, Budynas 2019, normas ISO de planos): no se verificaron en línea; conviene agregarlas a `1-paper/referencias/README.md`.
