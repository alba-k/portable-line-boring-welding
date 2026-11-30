# Mensaje para el docente: estado real del proyecto Mandriladora portátil

Estimado Ing. Daniel Asturizaga:

Le compartimos el proyecto con este mensaje para que **no pierda tiempo buscando cosas que no existen**. Aquí decimos con sinceridad qué se hizo, qué no se hizo y qué está aproximado. Todo lo que sigue se verificó en los archivos del proyecto y en los modelos de SolidWorks; donde algo no está terminado, lo decimos.

Proyecto: *Mandriladora portátil y sistema semiautomatizado de recargue por soldadura para alojamientos de pasadores* (IMT-211). Equipo: Mauri Yeison Alba Rodríguez y Julio Constantino Sandi Vargas.

---

## 1. Lectura rápida: qué hay y qué no

**Qué sí hay**
- **Informe en PDF** (`1-paper/Mandriladora_final.pdf`): problema, objetivos, método de los 5 pasos (necesidades, descomposición funcional, búsqueda externa e interna, exploración sistemática, filtrado, evaluación y selección del concepto AD), marco teórico, diseño CAD, análisis por elementos finitos, conclusiones y recomendaciones.
- **Modelo 3D en SolidWorks** de dos conjuntos principales: la **unidad de giro** (sinfín y corona con motor WEG W22 100L) y la **unidad de avance** (husillo Tr16×4 con motor paso a paso), más la **barra portaherramientas** con conos centradores, araña de sujeción, cuchara y antorcha.
- **Dos análisis CAE** (carcasa de la unidad de giro y barra) con sus limitaciones declaradas, y cálculos analíticos de la barra.
- **Capturas reales de SolidWorks** en el informe (ensambles en cuatro vistas, ensamble de avance, barra con antorcha y una vista explosionada).

**Qué NO hay (o no está terminado)**
- **No hay un ensamble general terminado de toda la máquina** ni plano del ensamble final.
- **No hay planos de SolidWorks dentro del informe**, salvo el del eje hueco 1002 si el equipo llega a entregarlo (ver sección 6). Los planos de Julio se retiraron porque tenían errores.
- **No hay prototipo impreso en 3D** ni estudio de movimiento: el avance se verificó de forma analítica.
- **No se cumple el límite de masa** (módulo más pesado ≤ 15 kg y máquina ≤ 35 kg).
- Los **soportes con rodamiento**, el **cable-manguera**, el **colector rotativo** y el **PLC con HMI** del concepto original **no están modelados**.

---

## 2. Organización de carpetas

Raíz del proyecto: `Project\Mandriladora\`

| Carpeta | Contenido |
|---|---|
| `1-paper\` | Informe en LaTeX (`Mandriladora.tex` y una carpeta por sección con su `.txt`, referencias y figuras) y los PDF. `Mandriladora_final.pdf` es el entregable. |
| `2-solidworks\2112nn-Mandriladora\` | Todo el CAD, con la estructura de la clase: |
| &nbsp;&nbsp;`00 Obsoletos` | Versiones anteriores. Nada se borra: lo que deja de servir se mueve aquí. |
| &nbsp;&nbsp;`01 Implantacion` | Reservada para el ensamble en su entorno (no se usó). |
| &nbsp;&nbsp;`02 Planos\01 Planos PDF` | PDF de planos. Aquí hay PDF generados con otro programa (se descartaron del informe) y los PDF de Julio. |
| &nbsp;&nbsp;`02 Planos\00 Plantillas` | Plantillas de plano con carimbo de la universidad: `Plano-UCB-A3-Carimbo.DRWDOT` (A3 horizontal) y `Plano-UCB-A4-Carimbo.DRWDOT` (A4 vertical). |
| &nbsp;&nbsp;`03 Diseno 3D` | Piezas y ensambles propios, codificados, en un solo nivel. |
| &nbsp;&nbsp;`03 Diseno 3D\01 Estudio 3D` | Piezas sin código, scripts de generación y estudios (soportes de prueba para imprimir, STEP exportados). |
| &nbsp;&nbsp;`04 Componentes` | Todo lo que se compra o se descarga (motores, rodamientos, retenes, tornillería, acoples), ordenado por tipo. |
| &nbsp;&nbsp;`analisis cae` | Ensamble y estudios del análisis por elementos finitos. |
| `3-planificacion\` | Cronograma y rúbricas. |
| `00-notas\` | Notas de trabajo, historial de cambios y este mensaje. |

---

## 3. Nomenclatura de piezas y ensamblajes

Seguimos la codificación de la clase (ejemplo del "burrito de carga"):

```
211203-15-1009-R00--Corona.SLDPRT
  │   │   │    │     └── Nombre de la pieza
  │   │   │    └──────── Revisión (R00, R01, R02...)
  │   │   └───────────── Contador (4 dígitos; la zona es única, "10")
  │   └───────────────── Tipo de plano: 15 = pieza fabricada, 30 = ensamble o subensamble
  └───────────────────── 211 = materia IMT-211; 2 = semestre; 03 = código de grupo
```

- **Se codifica** lo que fabricamos (piezas 15) y los subensambles y ensambles (30).
- **No se codifica** lo comercial: motores, rodamientos, retenes, tornillos, acoples. Esos van en `04 Componentes` con el nombre del fabricante (por ejemplo `Rodamiento--30205--Timken`, `Motor-WEG-W22-100L-B14T`).
- Cada pieza tiene un archivo `...--Variables.txt` con sus cotas principales. El script `ActualizarVariables.ps1` y los archivos `VariablesMaestro` y `VariablesPartes` de la unidad de giro actualizan las variables globales del modelo.

### Piezas propias (15) y ensambles (30) principales

**Unidad de giro** — 15-1002 Eje hueco portacorona · 15-1003 Casquillo del reductor · 15-1004 Tapa portarrodamiento · 15-1005 Cuerpo de la unidad de giro (carcasa) · 15-1006 Casquillo separador · 15-1009 Corona · 15-1010 Tornillo sinfín · 15-1012 y 15-1013 Tapas del sinfín (ciega y con retén) · 15-1024 Linterna del motor de giro · 15-1025 Base y cuna del motor.
Ensambles: 30-1001 Ensamble giro completo · 30-1002 Subensamble sinfín · 30-1003 Subensamble eje portacorona · 30-1007 Subensamble carcasa de giro.

**Unidad de avance** — 15-1011 Brida del motor de avance · 15-1014 Sinfín de avance · 15-1015 Corona de avance · 15-1016 Tapa del sinfín de avance · 15-1017 Eje de la corona de avance · 15-1018 Husillo de avance · 15-1020 Tapa del volante · 15-1022 Carcasa de avance (partes A y B) · 15-1023 Manivela del sinfín de avance · 15-1027 Carro de avance.
Ensambles: 30-1004 Unión del avance · 30-1005 Subensamble del avance · 30-1006 Subensamble del sinfín de avance · 30-1012 Carro de avance.

**Barra y herramienta** (piezas de Julio) — 15-1026 Barra portaherramientas · 15-1027 y 15-1028 Conos centradores · 15-1029 y 15-1030 Araña de sujeción (base y patita) · 15-1031 Cuchara · 15-1032 Punta de soldadura · 15-1033 Tubo largo de antorcha.
Ensambles: 30-1009 Ensamble preliminar barra y antorcha · 30-1010 Subensamble antorcha · 30-1011 Subensamble boquilla de soldadura.

**General** — 30-1000 Mandriladora (conjunto general, con las configuraciones Predeterminado, config_soldadura y config_instalacion).

> **Error de numeración que reconocemos:** el código **15-1027** está usado por dos cosas distintas: el carro de avance (piezas `CarroAvance--D50--...`) y el cono centrador superior de la barra. Hay que renumerar uno de los dos; no lo hicimos para no alterar las referencias de los ensambles.

---

## 4. Versiones, mejoras y obsoletos

- Las revisiones **R00 a R03** (y hasta R05 en la linterna) quedan en las carpetas `00 Obsoletos`; no se borró nada. Ejemplos reales: carcasa 15-1005 con R00, R01, R02 y R03; base y cuna 15-1025 con R00 y R01; linterna 15-1024 con R00 a R05; carcasa de avance 15-1022 con R00 y R01; unión del avance 30-1004 con R00 y R01.
- Hubo una **renumeración de subensambles el 25-11-2026**; los respaldos están en `00 Obsoletos` con las fechas en el nombre (por ejemplo `2026-11-25_numeracion_antigua`).
- Mejoras de diseño relevantes: el concepto pasó de un motorreductor con correa y soportes soldados a **sinfín y corona sobre eje hueco con motor asincrónico WEG**, un **avance independiente con husillo Tr16×4 y motor paso a paso**, y la **barra pasó de Ø50×1800 mm a Ø35×1000 mm en AISI 4140 recocido**. La fijación a la pieza pasó de pies soldados a **conos centradores y araña de sujeción**, sin soldar la máquina.

---

## 5. Análisis por elementos finitos (SolidWorks Simulation)

**Carcasa de la unidad de giro** (subensamble 30-1007, aluminio 6061-T6, Sy 275 MPa)
- Primera corrida **descartada**: se fijaron los asientos Ø110 y el modelo quedaba casi sin carga.
- Segunda corrida (sujeción en la base): tensión de von Mises máxima **2,612 MPa**, desplazamiento máximo **0,001027 mm**, deformación unitaria **2,59×10⁻⁵**, factor de seguridad ≈ **105** (275/2,612).
- **Limitaciones:** la sujeción se aplicó en toda la cara superior (resultado optimista), el máximo está junto a la sujeción (posible concentración numérica), no se anotó el tamaño de malla y no se comprobaron las reacciones ni el contacto de la junta entre mitades.

**Barra portaherramientas** (Ø35×1000 mm, AISI 4140 recocido, Sy 414 MPa)
- Tensión de von Mises máxima **77,7 MPa** junto a un agujero transversal de Ø10 mm, deformación **2,4×10⁻⁴**, factor de seguridad ≈ **5,3**.
- **Limitación importante:** el desplazamiento del estudio salió como movimiento de cuerpo rígido y **no es válido**; por eso la **flecha de la barra se toma del cálculo analítico**: con L = 1000 mm, a 50 mm del soporte 26,8 µm (caso C1) y 40,2 µm (C2), y en el centro de la luz 0,74 mm (C1) y 1,11 mm (C2). El valor de C2 a 50 mm supera la tolerancia IT7 de un alojamiento de Ø100 mm (35 µm).

**Qué no se hizo:** estudio de frecuencias, térmico, fatiga ni validación del FEA contra un ensayo. Los casos de carga (C1 a C3) usan una fuerza específica de corte de 2500 N/mm² tomada de bibliografía, sin ensayo propio.

---

## 6. Planos

- Se elaboraron **15 planos en SolidWorks** (11 de pieza y 4 de subensamble) con la plantilla de la universidad. **Se retiraron del informe porque tenían errores** (cotas encadenadas desfasadas hasta 1 mm en 11 de ellos y cajetines que debían corregirse). Solo 4 (eje hueco 1002, tapa 1004, corona 1009 y tornillo sinfín 1010) tenían las cotas corregidas.
- Existen además PDF de la carcasa 1005, la base y cuna 1025 y piezas del avance generados con otro programa (script), **no con SolidWorks**; tampoco se incluyeron.
- **El único plano que se pretende incluir** es el del **eje hueco portacorona (211203-15-1002 R00)**, que Json está terminando en SolidWorks. Si no aparece en el informe, es porque no se alcanzó a entregar.
- **No hay plano de ensamble final.** La rúbrica pide planos de piezas y de ensamble; hoy solo hay subensambles hechos y no se incluyen.

---

## 7. Capturas y vistas: se armaron sin guardar

Para no alterar las versiones de los modelos ni perder el hilo del trabajo, **la vista explosionada y otras vistas se crearon solo para tomar las capturas y no se guardaron** en los archivos. Por eso, si usted abre los modelos guardados:
- **No encontrará la vista explosionada** (la imagen está en el informe, pero el modelo guardado no la contiene).
- Las vistas isométrica, frontal, superior y derecha del informe son vistas estándar de SolidWorks, no vistas guardadas.
- Las capturas se tomaron con el modelo abierto, en solo lectura, sin modificar ni guardar nada.

---

## 8. Datos aproximados o con errores conocidos

- **Masas leídas del modelo:** unidad de giro (30-1001) **36,5 kg**, de los cuales el **motor WEG** aporta **19,3 kg**; unidad de avance (30-1005) 1,04 kg; carro de avance (30-1012) 0,59 kg; barra 14,3 kg; corona 3,66 kg; eje hueco 2,26 kg.
- **No se cumple el límite de 15 kg por módulo ni los 35 kg de la máquina completa** (la especificación lo exigía). El informe lo declara; la solución propuesta es transportar el motor aparte o aligerar la carcasa.
- **Error en el modelo:** la **cuchara (15-1031) figura con 984 kg** (geometría o material mal definido), por lo que la masa del ensamble general (30-1000, 1040 kg) y del ensamble de la barra (30-1009) **no son válidas**. La **barra con 14,3 kg** también parece alta para Ø35×1000 mm de acero (unos 7,5 kg): conviene verificar sus dimensiones.
- **Piezas importadas de STEP con material genérico "Acero"**: carcasa de avance (partes A y B), carro de avance, brida del motor de avance, conos centradores, araña de sujeción y tubo de antorcha. La punta de soldadura no tiene material asignado.
- **Materiales asignados en SolidWorks (leídos del modelo):** eje hueco, sinfín, sinfín de avance, eje de la corona de avance y barra en AISI 4140 recocido; corona y corona de avance en bronce CuSn12-C; husillo y casquillo separador en AISI 1045 estirado en frío; tapa portarrodamiento en AISI 1020 laminado en frío; tapa del sinfín de avance en aluminio 6061-T6; cuchara en acero aleado.
- **Configuraciones:** solo la corona (Predeterminado y B-DienteHelicoidal), la barra (Default y confg_50) y el ensamble general (tres configuraciones) tienen más de una; el significado de cada nombre quedó "por confirmar" en el informe.
- **Avance:** se verifica con el paso del husillo (4 mm por vuelta) y la relación de la reducción (i = 30, unos 0,13 mm por vuelta del motor). **No se midió en un estudio de movimiento ni con un prototipo.**
- **Concepto AD frente al diseño final:** la selección (sección 11) se hizo con un motorreductor, soldadura, cable-manguera, colector y PLC; el diseño detallado usa sinfín-corona con motor asincrónico, fijación mecánica y control no modelado. Está explicado en la subsección "Evolución del concepto en el diseño de detalle".
- **Proceso de soldadura:** el informe dice MIG, mientras notas de diseño y una carpeta de componentes mencionan TIG; no está unificado.
- **Cotas sin corregir:** 11 de los 15 planos de Julio (ya retirados).

---

## 9. Cómo revisarlo rápido

1. **Informe:** `1-paper/Mandriladora_final.pdf`. La sección 12 es el marco teórico; la 13 muestra el CAD con tablas de piezas y masas; la 14, el FEA; la 15, los planos (normas y carimbo); y la 16, las conclusiones.
2. **Modelo:** abrir `03 Diseno 3D\211203-30-1001-R00--EnsambleGiroCompleto-VelCorte.SLDASM` (giro) y `211203-30-1005-R00--SubEnsambleAvance.SLDASM` (avance).
3. **FEA:** carpeta `analisis cae`.
4. **Plantillas de plano:** `02 Planos\00 Plantillas`.

Agradecemos su tiempo. Cualquier punto que no coincida con lo aquí descrito se debe a que el trabajo aún estaba en curso; preferimos decirlo antes que dejar que lo busque sin encontrarlo.

Atentamente,
Mauri Yeison Alba Rodríguez y Julio Constantino Sandi Vargas
