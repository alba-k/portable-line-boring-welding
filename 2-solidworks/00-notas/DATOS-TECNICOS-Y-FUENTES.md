# Datos técnicos y fuentes para el CAD y el FEA

*Investigado por Claude el 01-11-2026 (noche), sin aprobación pendiente. No se modificó ningún archivo de cálculo ni del informe: lo que sigue son **propuestas para revisar**. Cada dato lleva su fuente; lo que no se pudo verificar dice "PENDIENTE".*

## 1. ⚠️ Hallazgo: el motor de 0,75 kW no encaja en el reductor NMRV040

- El BOM pide **C1 = motor 0,75 kW 4 polos, carcasa 80 B14, eje Ø19** y **C2 = reductor NMRV040 i = 10**.
- Las variantes de NMRV040 de Motovario que vende RS tienen entradas `090*11`, `105*14`, `140*11` y `160*14` (brida × eje del motor). **Ninguna tiene eje 19**, que es el de la carcasa 80.
  - Ejemplo: "NMRV040 10,0 105*14 18 U MV", par máximo de salida 59 N·m — https://uk.rs-online.com/web/b/motovario/?pn=6
- En cambio, el NMRV050 y el NMRV-P063 sí aparecen con entrada `…*19`, por ejemplo "NMRV050 15,0 200*19 25 U MV" (mismo enlace) y "NMRV-P063 20,0 120*19 25 U MV".
- **Conclusión probable** (deducida de los códigos, falta confirmar en el catálogo Motovario): para la carcasa 80 hace falta un **NMRV050**, o bajar a un motor de carcasa 71.
- El par no es problema: a la salida del reductor se necesitan ≈ 34,6 N·m (49,3 N·m en la barra ÷ 1,5 de la correa ÷ 0,95), por debajo de los 59 N·m del NMRV040 i = 10.
- **Decisión para Julio (módulo C):** cambiar C2 a NMRV050 i = 10 (el eje de salida pasa a Ø25, lo que afecta a la polea C3) o cambiar el motor. Se recomienda NMRV050, porque un motor de 0,55 kW quedaría justo con el caso C1 (37,5 N·m en la barra).

## 2. Fuerza específica de corte k_c (pendiente de Julio en 5.1)

- **Fórmula (Sandvik Coromant):** k_c = k_c1 · h_m^(−m_c). k_c1 es la fuerza para cortar una viruta de 1 mm² con espesor de 1 mm y vale para un ángulo de desprendimiento de 0°; con un ángulo más positivo, k_c baja.
  - Fuente: https://www.sandvik.coromant.com/en-gb/knowledge/materials/specific-cutting-force
- **Valores de k_c1** (tabla de Sandvik, recopilada en https://en.wikipedia.org/wiki/Cutting_force_(machining)):

| Material | k_c1 (N/mm²) | m_c |
|---|---:|---:|
| Acero no aleado, C < 0,55 % | 1 500 | 0,25 |
| Acero de baja aleación, sin templar | 1 700 | 0,25 |

- **Aplicado al recargue ER70S-6** (asimilable a acero no aleado de bajo C; usar baja aleación como cota superior), con κ_r = 90°, h_m = f:

| Avance f (mm/rev) | k_c no aleado | k_c baja aleación |
|---:|---:|---:|
| 0,20 (desbaste C1, C2) | 2 243 | 2 542 |
| 0,10 (acabado C3) | 2 667 | 3 023 |

- **Lectura:** los 2 500 N/mm² de `CASOS-DE-CARGA.md` están bien (conservadores) para el desbaste. En el acabado k_c sería hasta 3 023 N/mm², con F_c ≈ 60 N en vez de 50 N; no cambia ninguna conclusión.
- **Para citar en el informe:** Sandvik Coromant, "Specific cutting force" (enlace de arriba). Conviene confirmar el k_c1 en el catálogo técnico de Sandvik, grupo P (código CMC del acero).

## 3. Proporciones F_r/F_c y F_a/F_c: el axial probablemente está subestimado

- Hay ensayos de Kennametal en torneado de **AISI 4140 de 218 HB** (Isakov, Mizgalski y Brand, *Cutting Tool Engineering*: "Using a new calculation for determining cutting force components and power when turning"). Midieron:
  - **fuerza de avance / tangencial = 0,43–0,52**;
  - **fuerza radial / tangencial = 0,17–0,25**.
  - Fuente: https://ctemag.com/node/19945
- En el mandrinado de la barra, el avance (axial) equivale a F_a y la fuerza pasiva (radial) a F_r. `CASOS-DE-CARGA.md` usa F_r = 0,4·F_c y F_a = 0,3·F_c:
  - **F_r = 0,4 está del lado seguro** (lo medido es 0,17–0,25).
  - **F_a = 0,3 queda corto** (lo medido es 0,43–0,52).
- **Propuesta:** usar F_a = 0,5·F_c. En el caso C2: F_a = 375 N, y 750 N con factor 2, en vez de 300 N. Afecta al rodamiento axial 51106 (D8), a la tuerca KM6 y a la placa portarrodamiento en el FEA.
- **Advertencia:** en esos ensayos la geometría (ángulo de posición) y la profundidad (ap ≈ 5 mm) no son las nuestras; las proporciones cambian con κ_r y con ap/f. Es una referencia, no un valor exacto.

## 4. Masas de componentes (para el peso del accionamiento, hoy 14,5 kg)

| Componente | Masa | Fuente |
|---|---:|---|
| Motor 0,75 kW 4P carcasa 80 B14, **aluminio** (TEC IE3) | 11,7 kg | https://engineersmate.com/?p=113789 |
| Motor 0,75 kW 4P carcasa 80, aluminio (Universal Motors UM3A 80G-4) | 12 kg | https://backend.inverterdrive.com/file/Universal-Datasheet-UM3A-80-750W-4P-B5 |
| Motor 0,75 kW 4P carcasa 80, **hierro fundido** (WEG W22 B5), como referencia | 17,5 kg | https://backend.inverterdrive.com/group/Motors-AC/ac-Motor-WEG-12862524 |
| NEMA 23, 1,26 N·m, 56 mm (C1R y D5) | 0,662 kg | https://www.systeal.com/en/electronics/1387-nema-23-stepper-motor-126-nm.html |
| Reductor NMRV040 / NMRV050 | **PENDIENTE** | No se encontró una masa confiable; buscarla en el catálogo Motovario |
| Planetario NEMA 23 1:20 | **PENDIENTE** | — |

- Con un motor de aluminio de ≈ 12 kg, más el reductor y el paso a paso, el accionamiento probablemente pasa de 14,5 kg. Hay que confirmarlo con la masa real del reductor: afecta al voladizo de la pieza crítica y al presupuesto de 35 kg.
- El BOM es coherente con la encuesta (suministro monofásico de 220 V): el motor es trifásico de 220 V y lo alimenta el variador V20, que tiene entrada monofásica de 220 V.

## 5. Rodamiento C7 · SKF 6009-2RS1

- 45 × 75 × 16 mm; **C = 22,1 kN; C0 = 14,6 kN**.
  - Fuente: https://uk.rs-online.com/web/p/ball-bearings/2850778
- Masa ≈ 0,24 kg.
  - Fuente: https://www.industrybuying.com/deep-groove-ball-bearings-skf-BEA.DEE.82516604
- Frente a la reacción radial de diseño (1 272 N) sobra capacidad. El criterio sigue siendo la rigidez.

## 6. Materiales para SolidWorks

| Material | E (GPa) | ν | S_y (MPa) | S_u (MPa) | Fuente |
|---|---:|---:|---:|---:|---|
| ASTM A36 (placas, patines, bastidor) | 200 | 0,26 | 250 | 400–550 | https://en.wikipedia.org/wiki/A36_steel |
| AISI 4140 bonificado, Ø 10–100 mm (barra) | — | — | ≥ 740 | 930–1 080 | voestalpine: https://www.voestalpine.com/highperformancemetals/australia/app/uploads/sites/265/2024/08/Datasheet-4140-2026-v2.pdf |
| AISI 4140 bonificado, Ø 101–250 mm | — | — | ≥ 665 | 850–1 000 | mismo |

- Los 655 MPa que usa `CASOS-DE-CARGA.md` para la barra Ø35 están **del lado seguro**.
- En SolidWorks, revisar que el material asignado a la barra tenga un S_y coherente con esta tabla.

## 7. Pendiente de investigar

1. Catálogo Motovario: confirmar las entradas IEC del NMRV040 y el NMRV050, y sus masas.
2. Rótula SKF GE 45 ES (A3): capacidad y masa.
3. Correa HTD 5M de 15 mm: potencia transmisible a 97 rpm en la polea conducida.
4. Planetario NEMA 23 1:20 (C1R): par admisible y masa.
5. Dónde descargar los modelos 3D de los componentes comerciales para `04 Componentes` (SKF, Motovario, rodamientos lineales, husillo).
