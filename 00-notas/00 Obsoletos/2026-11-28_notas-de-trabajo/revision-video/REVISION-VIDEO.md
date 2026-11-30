# Revisión del informe frente al video TDG50

*03-11-2026 · Análisis de Claude para revisar con el equipo. No se modificó ningún archivo del informe.*

- Video: `videoplayback.mp4` (6 min 30 s) y `Video_fotogramas/sheet_01` a `sheet_03`. Montaje de la mandriladora en línea TDG50 (DTH Machines / Shenzhen Joysung).
- Informe revisado: vista previa del 03-11-2026 (65 páginas) y los `.txt` de `1-paper/`.
- Copia resaltada: `Mandriladora_resaltado.pdf` (misma carpeta). Tiene 2 hojas de leyenda al inicio, así que **página del PDF resaltado = página de la vista previa + 2**.
- Criterio: lo que no se parezca al video o no permita integrar la antorcha MIG es un punto a revisar. Amarillo = incoherente; **rojo = grave** (contradice al video o impide la antorcha).
- Los datos de la TDG50 marcados "(distribuidor)" vienen de las fichas de Proline Industrial (Nueva Zelanda), no del video. Conviene confirmarlos.

---

## 1. El video paso a paso

| # | Tiempo | Paso | Pieza | Cómo se fija | Función |
|---|---|---|---|---|---|
| 0 | 0:16 | Render 3D | Pieza tipo biela con **dos orejas**; un soporte en la cara exterior de **cada** oreja; barra larga; caja y motor en un extremo | — | Muestra la máquina armada |
| 1 | 0:20–0:32 | "Place the rapid centering system" | **Centrador rápido**: marco triangular negro con 3 perillas en T y un aro central | Se apoya en la cara de la oreja. Cómo se agarra al agujero: **no se ve** | Ubicar la barra en el centro del agujero |
| 2 | 0:36–0:48 | "Insert the boring bar in the rapid centering system" | Barra cromada, con agujeros transversales | Pasa por los centradores de las dos orejas | Materializa el eje |
| 3 | 0:52–1:04 | "Use tools measure hole, adjust the bar" | Herramienta de medición (**no se ve** cuál) | Se mide y se mueven las perillas | Centrar la barra en el agujero |
| 4 | 1:08–1:12 | Colocar el soporte | **Soporte de rodamiento** negro: rodamiento de brida (4 tornillos) y brazos con espárragos y tuercas regulables | Se desliza sobre la barra, que sigue centrada | Copia la posición centrada |
| 5 | 1:16–1:20 | "Fixed the mounting" | Pies de los brazos | **Punteado con soldadura** a la cara de la oreja | Fijación rígida |
| 6 | 1:28–1:44 | "Take off the rapid centering system" | Centrador y barra | Se sacan; quedan solo los soportes soldados | — |
| 7 | 1:44–1:52 | Reinsertar la barra | Barra | Pasa por los rodamientos de los dos soportes | Eje de trabajo |
| 8 | 1:52–2:20 | "Place the drive gearbox and electric motor, fixed them by screw" | **Caja de transmisión** (carcasa de aluminio) y **husillo de avance** paralelo a la barra | La barra **atraviesa** la caja y sale por detrás. El husillo se atornilla a un brazo del soporte | Dar giro y avance |
| 9 | 2:24–3:20 | Acoplar el motor | **Motor eléctrico portátil** con caja de interruptor (marca visible: Eibenstock) | Se encaja en el costado de la caja y se aprieta. Eje paralelo a la barra en el video; vertical en el render | Fuente de potencia |
| 10 | 3:24–4:12 | "Use bore measuring tool adjust the cutter for a right length" | **Cuchilla** cuadrada y **calibre medidor** | Se mete en un agujero transversal de la barra; se ajusta la salida con el calibre y se aprieta con llave Allen | Fijar el radio de corte |
| 11 | 4:16–4:56 | Ajuste del avance | **Topes** (anillos) y tuerca sobre el husillo; perilla en la caja | A mano | Fijar la carrera. Función exacta de la perilla: **no se ve** |
| 12 | 5:00–5:16 | "Starting boring the hole" | — | — | La barra gira y avanza; la cuchilla mandrina |
| 13 | 5:20–5:56 | "Place the facing head (option parts)" | **Cabezal de refrentado** con **rueda estrella** y carro portacuchilla radial | Se monta en la barra, junto a la cara interior de la oreja | Avance radial automático |
| 14 | 6:00–6:16 | "Starting facing repair" | — | — | Refrenta la cara de la oreja |

**Datos de la TDG50 / TDG50 Plus (distribuidor):** barra Ø50 (opción Ø35); Ø55–300 mm de mandrinado (Ø38 con la barra de Ø35); agujeros de cuchilla 16×16 cada 200 mm; barra de 1828 mm; caja de transmisión, volante, husillo con topes; motor de 1800 W a 230 V; avance mecánico de 0 a 0,5 mm/rev; reducción 3:1; carrera de 280 mm (Plus); calibre de cuchilla; centrador rápido; cabezal de refrentado opcional.

---

## 2. Tabla resumen de incoherencias

| N.º | Sección y archivo | Qué dice el informe | Qué muestra el video | Cambio propuesto | Prioridad |
|---|---|---|---|---|---|
| **R1** 🔴 | 6 `descomposicion-funcional.txt` (S2); 7 `busqueda-externa.txt` (implicaciones); 8 S2; 9 tabla; 10 AD punto 2; 12 tabla de módulos, 12.1, módulos C y D; 13; 15 | Rotación y avance en **dos cadenas** separadas: módulo C (motor, reductor, correa, manguito con chavetero) en un lado y módulo D (carro, husillo, NEMA 23) en el **extremo opuesto** | **Un conjunto en un extremo**: caja que la barra atraviesa, motor acoplado, husillo con topes anclado al soporte. La caja y la barra avanzan juntas. No se ve correa | Fusionar C y D en una **unidad motriz y de avance** en un extremo. **Decidir**: avance mecánico desde la caja (como el video) o husillo con motor propio (lo pide el recargue, ver R2) | Alta |
| **R2** 🔴 | 5 `necesidades-especificaciones.txt` (tabla); 4 objetivo 5; 12 módulo C (2.ª configuración); resumen | Recargue a 1–5 mm/rev y 0,3–3,2 rpm | Avance mecánico de 0 a 0,5 mm/rev (distribuidor). Velocidad: **no se ve** | La caja del video **no sirve tal cual para soldar**. Opciones: (a) motor paso a paso propio en el husillo para el recargue; (b) segunda relación en la caja; (c) unidad de recargue que se cambia por el motor | Alta |
| **R3** 🔴 | 12 módulo A y tabla; 8 S1.5; 7 fila del diseño propuesto; 11; 13; 14; 15; resumen | 4 patines A36 + placa de Al con ranuras ±10 mm + rótula GE 45 ES + buje | Soporte con rodamiento de brida y **brazos regulables** cuyos pies se puntean, con la barra ya centrada. Uno por oreja | Rediseñar el módulo A como el video. Las ranuras sobran. Se mantiene la idea de fijación temporal por soldadura | Alta |
| **R4** | 6 (S1); 8 S1; 12 módulo A | No hay centrador; se centra con las ranuras de la placa | Centrador rápido en cada oreja, se retira después de soldar | Agregar el centrador como pieza (y como alternativa en S1 o subfunción "centrar la barra") | Alta |
| **R5** | 7 tabla; 12 módulo B y configuraciones | Ø35 h6, chavetero 10×5, agujeros 12×12 cada 100 mm, L500/800/1000 | Barra cromada con agujeros transversales; Ø50 / 16×16 cada 200 mm / 1828 mm (distribuidor). Chavetero: **no se ve** | **Decidir** el diámetro (Ø35 o Ø50) y el largo. El chavetero depende de R1 | Media |
| **R6** | 8 S3; 9; 10 AD punto 3; 11; 12 módulo B; 14 | Brida rígida con centrador Ø50 y 4 pernos (S3.5); collar + bloque portacuchilla | Cuchilla en agujero transversal, con tornillo y **calibre de ajuste**; cabezales para diámetros grandes | Cuchilla directa en la barra (S3.2 es la más cercana). La brida puede quedar **solo para la antorcha** | Alta |
| **R7** | 6 caja negra y subfunciones; 12 | No hay refrentado | Cabezal de refrentado opcional con rueda estrella | Agregarlo como **accesorio opcional** (función y pieza) o dejarlo fuera del alcance de forma explícita | Media |
| **R8** 🔴 | 12 tabla y módulo E; 15 recomendación 4; 8 S5.4; 7; 5 N8 | Antorcha TIG WP-17, fuente TIG, encendido por alta frecuencia | (El video no suelda.) Decisión: MIG/GMAW | Cambiar a antorcha MIG. Justificar GMAW frente a la encuesta (GTAW 5/8) | Alta |
| **R9** | 12 módulo E; 7 implicaciones; 8 S4 | Porta-antorcha en la brida del collar; colector rotativo "abierto" | La caja ocupa un extremo; el otro queda libre | Antorcha en una abrazadera sobre la barra, entre las orejas. Cable-manguera por el **extremo libre** (opuesto a la caja) con colector rotativo, o por barra hueca. **Decidir** | Alta |
| **R10** | 12 módulo C; 7 tabla; 13 | Motor trifásico 0,75 kW + variador + NMRV040 i=10 + correa 24/36 | Motor portátil con interruptor acoplado a la caja; 1800 W, 230 V, reducción 3:1 (distribuidor) | Recalcular motor y reducción para mandrinado y recargue | Alta |
| **R11** | 8 S5; 10; 12 módulo E | PLC S7-1200, HMI, variador, drivers, sensores | Interruptor, volante y topes mecánicos. No se ve PLC | **Decidir** el nivel de control. El recargue sí necesita habilitar el arco y sincronizar el avance | Media |
| **R12** | 7 tabla de benchmarking y párrafo de York | La TDG50 no está; el antecedente más cercano es York | La TDG50 es la base | Agregar la TDG50 a la tabla y al texto | Alta |
| **R13** | 10 recombinación; 11 selección; resumen; 15 | Concepto AD = patines + correa + brida + conduit + PLC (4,15/5) | Otra arquitectura | **Decidir**: rehacer la recombinación o presentar el cambio como diseño de detalle | Alta |
| **R14** | 12 masa; 4 objetivo 3 | 34,8–36,3 kg con los módulos actuales | Masa: **no se ve** | Rehacer el presupuesto de masa | Media |
| **R15** | 13; 4 objetivo 4; resumen | Pieza crítica: placa de Al del lado motriz; cordón de patines | El que carga la caja y el motor es el soporte con brazos | Cambiar la pieza crítica y las sujeciones | Media |
| **R16** | 14 lista de planos | Patín, placa, manguito, carcasa, carro | Soporte, centrador, caja, husillo | Rehacer la lista después de R1, R3 y R6 | Baja |
| **R17** | 12.1 parámetros | Carrera de 150 mm | TDG50 Plus: 280 mm (distribuidor). Carrera real: **no se ve** | Verificar que cubra la oreja más el recargue de 60 mm | Baja |

---

## 3. Dónde encaja la antorcha MIG

1. **Montaje.** Igual que la cuchilla: sobre la barra, entre las orejas. Una abrazadera o collar con porta-antorcha (lo que hoy es la brida de B2 y el E1) y ajuste radial de la boquilla.
2. **Convivencia con la caja.** La caja queda en un extremo, fuera de la oreja. La antorcha trabaja dentro del alojamiento, así que no chocan.
3. **Cable-manguera.** No puede pasar por la caja. Dos opciones:
   - colector rotativo en el **extremo libre** de la barra (lado opuesto a la caja);
   - barra hueca que lleve gas y alambre hasta la antorcha.
4. **Avance y giro.** Es el punto crítico (R2): el avance de la caja (0–0,5 mm/rev) no sirve para 1–5 mm/rev. Una salida simple es mover el husillo con un motor paso a paso propio durante el recargue.
5. **Calor.** Hay que proteger el rodamiento del soporte y la caja del calor y de las salpicaduras. El análisis térmico ya figura como recomendación.

---

## 4. Resumen por sección

### 00 Resumen
- ✅ Problema, método y alcance.
- ✏️ Cambiar la descripción del concepto (R13), la pieza del FEA (R15) y el módulo impreso (R2).
- ❓ Depende del concepto final.

### 01 Introducción
- ✅ Contexto y método.
- ✏️ Se puede nombrar la TDG50 como referencia comercial (opcional).
- ❓ Nada.

### 02 Antecedentes
- ✅ Desgaste, Bolivia, ovalización, reparación.
- ✏️ Se puede agregar la TDG50 como ejemplo de mandriladora portátil (opcional).
- ❓ Nada.

### 03 Problemática
- ✅ Sin incoherencias.

### 04 Objetivos
- ✅ General y objetivos 1, 2 y 6.
- ✏️ Objetivo 3: masa (R14). Objetivo 4: pieza crítica (R15). Objetivo 5: avance de 1 a 5 mm/rev (R2).
- ❓ Qué módulo se imprime en 3D.

### 05 Necesidades y especificaciones
- ✅ Encuesta, necesidades y rangos.
- ✏️ Justificar GMAW frente a GTAW 5/8 (R8).
- ❓ La fila de 1–5 mm/rev se mantiene, pero obliga a resolver R2.

### 06 Descomposición funcional
- ✅ Caja negra, flujos y bloques S1–S5.
- ✏️ S2 "dos cadenas independientes" (R1). Agregar centrar la barra (R4), ajustar la cuchilla y el refrentado opcional (R7).
- ❓ R1: avance mecánico o motorizado.

### 07 Búsqueda externa
- ✅ Patentes, CLIMAX, Maucotools, Sir Meccanica, normas y secuencia de reparación (coincide con el video: centrar, mandrinar, recargar, mandrinar).
- ✏️ Agregar la TDG50 (R12). Revisar la implicación "rotación y avance independientes" (R1) y la fila del diseño propuesto (R3, R5, R10).
- ❓ Datos de la TDG50 a confirmar.

### 08 Búsqueda interna
- ✅ Las 30 alternativas siguen siendo válidas como exploración.
- ✏️ S1: falta el centrador (R4); S1.5 describe patines (R3). S2: falta "motor + caja en el extremo de la barra con avance por husillo" (R1, R10). S3: falta la cuchilla en agujero con calibre (R6). S5.4 menciona TIG (R8).
- ❓ Agregar alternativas nuevas (S1.7, S2.7, S3.7) o ajustar las existentes.

### 09 Exploración sistemática
- ✅ Los descartes son coherentes.
- ✏️ La opción de S2 más cercana al video es el motorreductor, no la correa (R1).
- ❓ Depende de lo que se agregue en la Sección 8.

### 10 Filtrado de conceptos
- ✅ Método y matriz.
- ✏️ Modelo AD: correa (R1), brida (R6) y PLC (R11) no coinciden con el video (R13).
- ❓ Rehacer la recombinación o justificar el cambio.

### 11 Evaluación y selección
- ✅ Pesos y sensibilidad.
- ✏️ La justificación se apoya en patines, brida y PLC (R13).
- ❓ Depende de R13.

### 12 Diseño CAD
- ✅ Dos soportes, uno por oreja (coincide). Barra que atraviesa los alojamientos. Configuraciones paramétricas como idea.
- ✏️ Es la sección más afectada: módulos A (R3, R4), B (R5, R6), C y D (R1, R2, R10), E (R8, R9), masa (R14) y carrera (R17).
- ❓ R1, R2, R5, R9 y R11.

### 13 Análisis FEA
- ✅ Casos de carga y método de la barra.
- ✏️ Pieza crítica, sujeciones y cordón (R15); motor de 0,75 kW (R10).
- ❓ Diámetro de la barra (R5) cambia la flecha.

### 14 Planos
- ✅ Normas y carimbo.
- ✏️ Lista de planos (R16).
- ❓ Después de R1, R3 y R6.

### 15 Conclusiones y recomendaciones
- ✅ Recomendaciones 1, 2 y 5.
- ✏️ Conclusión 3 (R13, R3). Recomendación 4: "fuente TIG" (R8). Recomendación 3: masa (R14).
- ❓ Se reescriben al final.

### Fuera del informe (afectados, sin tocar)
- `2-solidworks/00-notas/ESPECIFICACION-MODULOS.md` y `BOM.csv`: todos los módulos A–E.
- `2-solidworks/analisis-fea/CASOS-DE-CARGA.md`.

---

## 5. Preguntas (cosas que no se ven en el video)

1. ¿Cómo se agarra el centrador rápido al agujero? ¿Tiene puntas que entran al agujero o se centra por fuera?
2. ¿Cuántos brazos tiene cada soporte?
3. ¿El rodamiento del soporte es de rótula (autoalineable)?
4. ¿La barra tiene chavetero? ¿Cómo arrastra la caja a la barra?
5. ¿Para qué sirve la perilla de la caja (embrague o selector de avance)?
6. ¿Qué herramienta usan en 0:52 para medir el agujero?

## 6. Decisiones pendientes (para tratar una por una)

1. **R1/R2:** avance mecánico de la caja, husillo motorizado o los dos.
2. **R5:** barra de Ø35 o de Ø50, y largo.
3. **R9:** colector en el extremo libre o barra hueca.
4. **R11:** PLC o un control más simple.
5. **R13:** rehacer la recombinación o justificar el cambio.
6. **R7:** cabezal de refrentado dentro o fuera del alcance.

## Fuentes

- [Promax TDG50 Line Borer, ficha PDF (Proline Industrial)](https://www.prolineindustrial.co.nz/images/uploaded/ProductPDFs/1687914990997-TDG50%20Line%20Boring%20POS%20PWS.pdf)
- [TDG50 Plus Line Boring, ficha PDF (Proline Industrial)](https://www.prolineindustrial.co.nz/images/uploaded/ProductPDFs/1652223990254-TDG50%20Plus%20Line%20Boring.pdf)
- [Promax TDG50 Plus Line Borer (Proline Industrial)](https://www.prolineindustrial.co.nz/product/promax-tdg50-plus-line-borer)
