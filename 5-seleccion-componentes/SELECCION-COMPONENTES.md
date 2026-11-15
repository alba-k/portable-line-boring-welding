# Selección de componentes · Concepto AD

*Mandriladora portátil y sistema de recargue · IMT-211 · 04/11/2026. Preparado por Claude a partir de una búsqueda en internet; para revisar con el docente.*

> **Sobre las descargas:** desde este entorno no se pueden bajar archivos de las webs de los fabricantes (las conexiones se rechazan). Por eso la carpeta trae los **datos verificados** de cada componente y un archivo `ENLACES-DESCARGA.html` con los enlaces directos a fichas técnicas y modelos CAD. Al abrirlo en tu navegador, se descarga cada archivo con un clic.

Figura de planteamiento: `planteamiento-AD-comercial-vs-diseno.png`, que marca qué se compra **[C]**, qué se diseña **[D]** y qué material comercial se mecaniza **[M]**.

---

## 1. Referencia: qué usa la TDG50 (el modelo del video)

Datos de la ficha del distribuidor (Proline, *TDG50 Line Boring POS*):

| Elemento | TDG50 | Qué nos dice para el diseño |
|---|---|---|
| Motor | 1800 W, 230/110 V, monofásico; motor de 6,8 kg | Un solo motor eléctrico portátil en un extremo |
| Velocidad de la barra | Dos gamas: 0–49 y 0–98 rpm | Usa **dos velocidades**, como nuestra caja |
| Unidad motriz | Caja de giro y avance integrados, 9,5 kg, se monta en cualquier punto de la barra | Giro y avance en una sola unidad |
| Avance | Mecánico, 0–0,5 mm/rev; husillo de 280 mm de carrera | Carrera de referencia: 280 mm |
| Barra | 42CrMo cromada, Ø50 × 1828 mm (opción Ø35), agujeros cada 200 mm | Barra comercial que se mecaniza |
| Cuchillas | Cabezales para cuchillas cuadradas de 16 × 16 mm; portaplaquitas de 16 y 12 mm | Asiento transversal de 16 × 16 mm |
| Soportes | Kit de montaje B con **rótulas esféricas** | Rótula (cojinete esférico) en cada soporte |
| Centrado | Sistema de centrado rápido, montaje magnético | Centrador antes de soldar los pies |
| Soldadura | Opcional: bore welder BW350/BW360 (42–45 kg) | Recargue con equipo MIG |

Otros equipos como referencia: la CLIMAX BB3000 usa un motor universal de 0,74 kW con reductor 7,5:1, da hasta 122 N·m en la barra y tiene dos velocidades. La MAUCOTOOLS LBM800X combina mandrinado y soldadura, con motor de 2300 W, caja de 4 velocidades (30–630 rpm) y avance con motor sin escobillas de 125 W.

---

## 2. Resumen por módulo: qué se compra y qué se diseña

| Mód. | Componente | Tipo | Modelo propuesto | Dato clave verificado |
|---|---|---|---|---|
| A | Rótula del soporte | **[C]** | SKF GE 50 ES (o GE 50 ES-2RS, con sellos) | 50 × 75 × 35 mm; C = 156 kN; C₀ = 780 kN; 0,56 kg |
| A | Cuerpo del soporte, brazos con espárragos y pies punteables | **[D]** | Diseño propio (acero en los pies, por soldabilidad) | Aloja la rótula de Ø75 |
| A | Centrador de la barra | **[D]** | Diseño propio (la TDG50 lo trae como accesorio magnético) | — |
| B | Barra | **[M]** | Barra 42CrMo / AISI 4140 Ø50 (como la TDG50) | Se mecanizan agujeros 16 × 16 y un tramo hueco |
| B | Cuchilla | **[C]** | Cuchilla HSS 16 × 16 o portaplaquita de 16 mm | Medida de la TDG50 |
| B | Porta-antorcha para el asiento | **[D]** | Diseño propio | Entra en el agujero de 16 × 16 |
| C | Motor + driver | **[C]** | Oriental Motor BMU 400 W, 1~ 200–240 V (driver BMUD400-S) | 80–4000 r/min (1:50); con reductor, ver §3.1 |
| C | Reductor del motor | **[C]** | Reductor de ejes paralelos de la serie BMU | 30:1 → 31,7 N·m (2,7–120 r/min); 50:1 → 49,9 N·m (1,6–72 r/min) |
| C | Marcha lenta (recargue) | **[C]** | Reductor de tornillo sinfín NMRV030 / MRVR030 | Hay relaciones de 7,5:1 a 60:1 |
| C | Carcasa de la caja de dos velocidades y acople a la barra | **[D]** | Diseño propio | Une el reductor, el sinfín y la barra |
| D | Motor de avance | **[C]** | STEPPERONLINE 23HS30-2804S (NEMA 23) | 1,9 N·m; 2,8 A/fase; 57 × 57 × 76 mm; trae STEP y ficha |
| D | Driver del motor de avance | **[C]** | DM556T | 1,8–5,6 A; 20–50 V CC; NEMA 23/24/34 |
| D | Husillo y tuerca | **[C]** | Husillo Tr16 × 4 + tuerca de bronce con brida (CONTI FFR16AR) | Brida Ø48 mm, espesor 12 mm |
| D | Placa base y carro de avance | **[D]** | Diseño propio | — |
| E | Antorcha MIG | **[C]** | Antorcha de máquina recta (familia Binzel ABIMIG MT) o antorcha de bore welder | Ver §3.5 |
| E | Colector rotativo (alambre, gas y corriente) | **[D]** / [C] por definir | Diseño propio basado en los conectores rotativos patentados (US 7 665 996, US 7 854 615) | No encontré un repuesto comercial con ficha pública |
| E | Cable-manguera MIG | **[C]** | El de la antorcha | — |
| E | PLC | **[C]** | Siemens S7-1200 CPU 1212C DC/DC/DC (6ES7212-1AE40-0XB0) | 4 salidas de pulsos de 100 kHz |
| E | HMI, fuentes, gabinete, sensores M12 | **[C]** | Los de la BOM anterior (KTP400, fuentes 24/48 V, caja IP54) | Sin cambio |

---

## 3. Fichas y comprobación con nuestros datos

Datos de partida del informe: par máximo en la barra **37,5 N·m** (caso C1, Sección 13); velocidades **10–193 rpm** (mandrinado) y **0,3–3,2 rpm** (recargue); empuje de avance **350 N → 0,64 N·m** en el husillo.

### 3.1 Motor de giro: Oriental Motor BMU 400 W [C]
- Motor sin escobillas con driver que se configura con una perilla; entrada monofásica de 200–240 V (driver BMUD400-S).
- Rango del motor: 80–4000 r/min (relación 1:50).
- Con reductor de ejes paralelos (catálogo de 400 W): 5,4 N·m (16–720 r/min), 10,9 N·m (8–360), 31,7 N·m (2,7–120) y 49,9 N·m (1,6–72). Las relaciones 5:1, 10:1, 30:1 y 50:1 las deduje del rango de velocidad (80/16 = 5, etc.); hay que confirmarlas en la ficha.
- La versión monofásica de 200–240 V del driver de 400 W salió en noviembre de 2025 (comunicado de Oriental Motor USA).

**Comprobación:**
- **Par:** solo el **50:1** supera los 37,5 N·m (49,9 N·m). El 30:1 se queda corto (31,7 N·m).
- **Velocidad:** con 50:1 se llega a **72 rpm**, no a 193 rpm. Para comparar, la TDG50 llega a **98 rpm**. **Hay que revisar si 193 rpm es necesario**, porque solo hace falta en los alojamientos más pequeños.
- **Recargue:** con 50:1, el motor tendría que girar a 15–160 r/min para dar 0,3–3,2 rpm, y el mínimo del motor es 80 r/min. Hace falta la **marcha lenta**: un sinfín de 10:1 daría 0,16–8 rpm y cubriría el rango. *Preliminar: falta comprobar el par del sinfín en la marcha lenta.*
- **Potencia:** 400 W frente a los 1800 W de la TDG50. El par alcanza para nuestro caso C1, pero la TDG50 está pensada para cortes más grandes.

### 3.2 Reductor de sinfín para la marcha lenta [C]
- Motovario NMRV030: relaciones de 7,5 a 60. Por ejemplo, 10:1 → 25 N·m máx.; 60:1 → 19 N·m (eje de 14 mm).
- STEPPERONLINE MRVR030 60:1 (brida de entrada IEC 56B5, eje hueco de 14 mm, 1,24 kg).

### 3.3 Motor de avance: STEPPERONLINE 23HS30-2804S + driver DM556T [C]
- 1,9 N·m de par de retención; 2,8 A/fase; paso de 1,8°; 57 × 57 × 76 mm.
- **Comprobación:** necesita 0,64 N·m → margen ≈ 3 veces ✅.
- DM556T: 1,8–5,6 A y 20–50 V CC → acepta los 2,8 A del motor ✅.
- El PLC 1212C DC/DC/DC tiene 4 salidas de pulsos de 100 kHz; el avance usa una ✅.

### 3.4 Rótula del soporte: SKF GE 50 ES [C]
- d = 50 mm, D = 75 mm, B = 35 mm; capacidad dinámica 156 kN y estática 780 kN; 0,56 kg.
- La TDG50 también usa rótulas esféricas en su kit de montaje.
- **Ojo:** una unidad con brida UCF210 (rodamiento de bolas) **fija el eje con prisioneros**, y nuestra barra tiene que **girar y deslizar**. Por eso se propone la rótula con un buje, no el UCF210. Hay que definirlo en el diseño de detalle.

### 3.5 Antorcha MIG [C]
- Los equipos de bore welding usan antorchas rectas intercambiables según el diámetro. CLIMAX/BORTECH, por ejemplo: #00 para 22,4–45,7 mm, #0 para 44,5–76,2 mm y #1 para 69,9–139,7 mm.
- Antorchas de máquina comerciales: catálogo Binzel, «MIG/MAG machine welding torches» (ABIMIG MT).
- **Pendiente:** elegir el amperaje y el largo según la fuente MIG del taller.

### 3.6 Husillo de avance [C]
- Husillo Tr16 × 4 con tuerca de bronce con brida (CONTI FFR16AR: brida Ø48 mm, espesor 12 mm, 0,246 kg).
- Alternativa de tuerca cilíndrica: Roton 91416 (bronce, carga de trabajo 2000 lb).

---

## 4. Piezas de diseño propio [D]: qué fijan los comerciales

| Pieza [D] | Interfaz que fija el componente comercial |
|---|---|
| Cuerpo del soporte | Alojamiento de Ø75 para la GE 50 ES (35 mm de ancho) |
| Brazos y pies punteables | Espárragos regulables; pies de acero soldable |
| Centrador | Barra de Ø50 |
| Barra (mecanizado) | Agujeros de 16 × 16 para la cuchilla; tramo hueco para el MIG |
| Porta-antorcha | Agujero de 16 × 16 y diámetro de la antorcha elegida |
| Carcasa de la caja de 2 velocidades | Eje de salida del reductor BMU y brida del sinfín NMRV030 |
| Acople motorreductor–barra | Eje del reductor y barra de Ø50 |
| Placa base y carro de avance | NEMA 23 (57 mm), tuerca FFR16AR (brida Ø48) |
| Colector rotativo | Cable-manguera de la antorcha y tramo hueco de la barra |

---

## 5. Decisiones pendientes (para el equipo y el docente)
1. **Potencia y reductor del motor de giro:** BMU 400 W con 50:1 (cumple el par de 37,5 N·m) o un motor mayor, como la TDG50 (1800 W).
2. **Velocidad máxima de mandrinado:** ¿se mantiene 193 rpm o se baja a unos 98 rpm, como la TDG50?
3. **Diámetro de la barra:** Ø50 (como la TDG50); la Ø35 queda como opción.
4. **Antorcha y colector:** amperaje de la fuente del taller; si el colector se compra o se diseña.

---

## 6. Fuentes
- Proline Industrial, *TDG50 Line Boring POS PWS* (PDF): https://www.prolineindustrial.co.nz/images/uploaded/ProductPDFs/1687914990997-TDG50%20Line%20Boring%20POS%20PWS.pdf
- CLIMAX BB3000 (DirectIndustry): https://www.directindustry.com/prod/climax/product-168143-2552448.html
- MAUCOTOOLS LBM800X (DirectIndustry): https://www.directindustry.com/prod/maucotools-srl/product-172747-2869115.html
- Oriental Motor, BMU 400 W: https://catalog.orientalmotor.com/cs/viewitems/all-categories/400w-bmu-series-brushless-dc-motors
- Oriental Motor, serie BMU: https://catalog.orientalmotor.com/category/bmu-series-brushless-dc-motor-speed-control
- Oriental Motor, comunicado del 14/11/2025 (BMU 400 W monofásico): https://www.orientalmotor.com/company/pr/press-release-11-14-2025-expanded-bmu-ble2-drivers.html
- MISUMI, drivers BMU (BMUD400-S): https://my.misumi-ec.com/vona2/detail/221303549896/
- Motovario NMRV030 (RS): https://uk.rs-online.com/web/b/motovario/?pn=8
- STEPPERONLINE MRVR030 60:1: https://www.omc-stepperonline.com/mrvr030-worm-drive-gearbox-60-1-ratio-9mm-input-shaft-with-56b5-motor-input-flange-mrvr030ab3-g60-d9
- STEPPERONLINE 23HS30-2804S2 (STEP y ficha): https://www.omc-stepperonline.com/nema-23-bipolar-1-9nm-269-06oz-in-2-8a-57x57x76mm-4-wires-8mm-shaft-23hs30-2804s2
- DM556T: https://ozrobotics.com/shop/digital-stepper-driver-for-nema-23-24-34-stepper-motor/
- SKF GE 50 ES: https://www.klium.nl/en/skf-ge-50-es-joint-bearing-50-x-75-x-35-mm-79943 · https://au.rs-online.com/web/p/plain-bearings/2176729
- UCF210 (para comparar): https://www.sp-spareparts.de/en/p/ucf210-fag
- CONTI Tr16×4 FFR16AR: https://www.albeco.com.pl/en/product/RY6E/trapezoidal-nut-tr16x4-ffr16ar-kolnierzowa-braz-conti.html
- Siemens 1212C DC/DC/DC: https://elit.ee/product@6ES7212-1AE40-0XB0.html
- CLIMAX/BORTECH, consumibles de bore welding: https://www.climaxportable.com/wp-content/uploads/2016/02/WeldQR-Consumables-Quick-Ref-E.pdf
- Catálogo MIG Binzel: https://cdn.shopify.com/s/files/1/0515/8305/8084/files/binzel_mig_catalogue.pdf
- Patente US 7 665 996, conector rotativo para antorcha: https://patents.google.com/patent/US7665996
