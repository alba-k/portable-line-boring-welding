# 01 · Proceso de soldadura del recargue: MIG o TIG

**Estado:** 🟡 Abierta, esperando decisión · **Decide:** el equipo · **Fecha:** 26-10-2026
**Origen:** revisión completa del informe (`3-planificacion/00-notas/PENDIENTES-Y-MEJORAS.md` §5, punto 1)

## Situación
- La encuesta indica que en los talleres locales se usa más **TIG / GTAW (5 de 8 técnicos)**.
- Por eso el **módulo E** del diseño usa una antorcha TIG WP-17 de 150 A (Sección 12).
- Pero **todos los equipos comerciales de recargue** revisados en la Sección 07 (CLIMAX BW3000, York 830 Smart Weld, Sir Meccanica WS, Maucotools) y el estudio de Torims *et al.* (2011) usan **MIG / GMAW con alambre continuo**.
- Con TIG, el material de aporte tiene que entrar por separado: hace falta un **alimentador de alambre frío**, que hoy **no figura** en el módulo E ni en el BOM.

## Alternativas

| Opción | Qué cambia | A favor | En contra |
|---|---|---|---|
| **A. MIG como principal, TIG opcional** (recomendada) | Especificación de proceso, módulo E (antorcha MIG y alimentador externo de la fuente) y texto de las secciones 05, 12 y 15. | Coincide con todo el mercado y la literatura. Más simple de automatizar: el alambre llega por la propia antorcha. La encuesta ya menciona GMAW como opción. | Se aparta del proceso más usado hoy en los talleres encuestados; hay que justificarlo en el texto. |
| B. Mantener TIG | Agregar al módulo E y al BOM un alimentador de alambre frío con su control y justificarlo en la Sección 12. | Respeta la práctica local que reporta la encuesta. | Más piezas, más control (sincronizar alambre, arco y giro) y ningún equipo comercial de referencia para comparar. |

## Recomendación
Opción **A**: coherente con el *benchmarking* de la Sección 07 y con menos piezas que modelar en un plazo corto.

## Qué revisar (Julio)
- ¿La encuesta pregunta por el proceso para **recargue** o para soldadura en general? Si es en general, el argumento a favor de MIG es más fuerte.
- Si el equipo elige B, revisar que el alimentador de alambre frío entre en la masa máxima de 35 kg.
