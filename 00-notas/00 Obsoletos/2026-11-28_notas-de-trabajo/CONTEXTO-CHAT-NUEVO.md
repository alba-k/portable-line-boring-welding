# Contexto del proyecto — Mandriladora Portátil IMT-211
*Pega este bloque completo al inicio de un chat nuevo para retomar el proyecto.*

---

## Proyecto

**Materia:** IMT-211 CAD, CAE y Prototipado Rápido — UCB  
**Equipo:** Mauri Yeison Alba Rodríguez (tú) y Julio Constantino Sandi Vargas  
**Carpeta en el PC:**
`D:\5th-semester\[IMT-211] CAD, CAE Y PROTOTIPADO (ASTURIZAGA HURTADO DE MENDOZA DANIEL RAUL)\Project\Mandriladora`

**Descripción:** Sistema semiautomatizado de recargue por soldadura MIG (GMAW) para alojamientos de pasadores desgastados. Incluye mandriladora portátil giratoria + sistema de deposición.

**Concepto seleccionado (Modelo AD):**
- Módulo A: soportes con rodamiento, brazos punteados y centrador
- Módulo B: barra con asiento transversal y porta-antorcha
- Módulo C: motorreductor BLDC 220 V y caja de dos velocidades
- Módulo D: avance axial con motor paso a paso, asiento en la barra, PLC
- Soldadura GMAW (MIG), colector de anillos, conduit

**Puntaje fase 1:** 73,4 / 100 (con descuentos por exploración, conceptos, filtrado y evaluación, ya corregidos).  
**Resultado evaluación de conceptos:** AD = 4,14 vs B = 3,72 (pesos 24/24/24/14/14 %).

---

## Reglas permanentes

1. Responde en español, en pasos cortos.
2. No inventes datos, cálculos ni resultados: si falta un dato, pregúntame.
3. No borres archivos (usa `_to_delete/`). Pide permiso antes de editar el `.tex`.
4. Colores en el cronograma: Mauri = morado `#7b3fe4`, Julio = turquesa `#148fa8`, Ambos = gris `#66708a`.
5. **C** (`avanceClaude`) = lo que reporta Claude. **Revisado** (`avance`) = lo que confirma Mauri; ese manda. Claude nunca toca "Revisado" salvo que yo lo pida.
6. Cada vez que termines una tarea, actualiza el C de esa actividad en el cronograma (artefacto) y anota el cambio en el `00-notas` correspondiente.
7. Git lo hago yo; no hagas commit.

---

## Artefacto del cronograma

- **Slug:** `0cda95e3-021a-4da6-9632-59f11e0002e6`
- Colecciones: `fases`, `hitos`, `tareas`, `entregables`, `historial`
- Campos de cada tarea: `codigo`, `fase`, `resp`, `inicio`, `fin`, `peso`, `nombre`, `avance` (Revisado), `avanceClaude` (C), `notaClaude`, `actualizado`
- Campos de historial: `tarea`, `avance`, `tipo` ("claude" o "revision"), `nota`, `fecha`, `autor`
- Siempre usa `ifVersion` para escribir

---

## Estructura de carpetas

```
Mandriladora/
  00-notas/           ← notas generales e HISTORIAL-CAMBIOS.md
  1-paper/            ← informe LaTeX
    00-notas/
    planos/
    referencias/
    02-portada/ … 15-conclusiones-recomendaciones/
    08-busqueda-interna/recursos/   ← alt-s1-1.png … alt-s5-6.png (30 imágenes)
    09-exploracion-sistematica/
    10-filtrado-conceptos/
    11-evaluacion-seleccion/
  2-solidworks/       ← modelos CAD (vacío aún)
    00-notas/
    analisis-fea/
  3-planificacion/
    00-notas/         ← REGISTRO-CRONOGRAMA.md, LISTA-04-11.md
    cronograma/       ← cronograma-datos.json
    rubrica/
  4-clases-referencias/
  README.md
```

---

## Estado actual del cronograma (15-11-2026)

### Fase 1 — Informe conceptual

| Código | Tarea | C | Revisado |
|--------|-------|---|---------|
| 1.1 | Auditoría rúbrica | 100 | 100 ✅ |
| 1.2 | Problemática | 100 | 100 ✅ |
| 1.3 | Objetivos y resumen | 90 | 90 — falta resumen con cifras finales (4,14; masa; FEA) y descripción AD |
| 1.4 | Exploración sistemática (Sec. 9) | 100 | 0 — TikZ, 162 combinaciones, listo |
| 1.5 | Generación de conceptos (Sec. 8) | 100 | 0 — 30 imágenes listas |
| 1.6 | Filtrado y evaluación (Secs. 10–11) | 100 | 0 — AD=4,14 seleccionado |
| 1.7 | Necesidades y especificaciones (Sec. 5) | 100 | 100 ✅ |
| 1.8 | Descomposición funcional (Sec. 6) | 100 | 100 ✅ |
| 1.9 | Búsqueda externa (Sec. 7) | 100 | 100 ✅ |
| 1.10 | Ilustrar 30 alternativas | 100 | 100 ✅ — S5.4 TIG→MIG resuelto |

### Fase 2 — CAD preliminar

| Código | Tarea | C | Revisado |
|--------|-------|---|---------|
| 2.1 | BOM (45 ítems) | 100 | 0 |
| 2.2 | Croquis maestro / esqueleto | 0 | 0 — sin archivo SW |

### Fase 3 — Módulos CAD

Todos en C=0, Rev=0. Sin archivos `.SLDPRT` ni `.SLDASM` todavía.

| Código | Nombre actualizado |
|--------|-------------------|
| 3.1 | Módulo A: soportes con rodamiento, brazos punteados y centrador |
| 3.2 | Módulo B: barra con asiento transversal y porta-antorcha |
| 3.3 | Módulo C: motorreductor BLDC 220 V y caja de dos velocidades |
| 3.4 | Módulo D: portaherramienta y avance axial |
| 3.5 | Módulo E: cable-manguera, soportes y gabinete PLC/HMI |
| 3.6 | Configuraciones paramétricas |
| 3.7 | Materiales, colores y masa total |

### Fases 4–6 — Ensamble, FEA y Planos

Todas en C=0, Rev=0. Sin archivos.

### Fase 5 — CAE

| Código | Tarea | C | Revisado |
|--------|-------|---|---------|
| 5.1 | Casos de carga | 90 | 0 — pendiente: voladizo durante recargue y motorreductor en extremo |

### Fase 7 — Prototipado

| Código | Tarea | C |
|--------|-------|---|
| 7.1 | Elegir módulo a prototipar | 10 — propuesto: Módulo D |

### Fase 8 — Redacción final

| Código | Tarea | C | Nota |
|--------|-------|---|------|
| 8.1 | Diseño detallado (Sec. 12) | 40 | Tabla 9 desactualizada: aún dice correa dentada, brida, TIG, 0,75 kW sinfín. Rehacer con AD nuevo |
| 8.2 | Conclusiones (Sec. 15) | 30 | Solo cifras actualizadas; texto aún menciona correa y TIG |
| 8.3 | Formato y bibliografía | 40 | 63 páginas, 0 errores en MiKTeX (v02); falta revisión ortográfica |
| 8.4 | Revisión final contra rúbrica | 0 | — |

---

## Fechas clave

| Fecha | Hito |
|-------|------|
| 16/10 | Cronograma entregado |
| 04/11 | Revisión 1.ª etapa (ya pasó) |
| **20/11** | **Segunda entrega** |
| 27/11 | Contingencia |

---

## Pendientes urgentes (para el 20/11)

1. **Sec. 12 (8.1):** rehacer Tabla 9 con el AD nuevo.
2. **Sec. 15 (8.2):** corregir conclusiones (quitar correa/brida/TIG).
3. **Resumen (1.3):** párrafo con cifras finales (AD 4,14, masa, FEA).
4. **CAD módulos A–D:** empezar modelos 3D en SolidWorks.
5. **FEA (5.2):** análisis estático de al menos la pieza crítica.
6. **Planos (6.1–6.3):** carimbo + planos de piezas y ensamble.

---

## Compilación LaTeX

- Compilar con MiKTeX en Windows usando el `.bat` de la carpeta `1-paper/`.
- En el entorno remoto faltan `babel-spanish` e `IEEEtran`; no compilar aquí.
- Pedir permiso antes de editar cualquier `.tex`.

---

## Datos técnicos relevantes

- Diámetros: Ø30–150 mm | Longitudes: 100–600 mm
- Masa máx: ≤35 kg (portátil), pieza ≤15 kg
- Alimentación: 220 V monofásico
- Proceso: GMAW (MIG), alambre continuo, antorcha comercial
- FS ≥ 2, flecha < IT7, avance 1–5 mm/rev
- k_c ≈ 2243–2542 N/mm², F_a = 0,5·F_c
- Reductor propuesto: NMRV050 (el NMRV040 no acepta eje Ø19 del motor de carcasa 80)
