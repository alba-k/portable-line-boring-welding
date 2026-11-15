# Propuesta · Sección 12.3 «Materiales y apariencia» (Tabla 10)

*IMT-211 · Concepto AD · 04/11/2026 · Propuesta para aprobar; el informe NO se ha modificado.*

Leídos: SELECCION-COMPONENTES.md, diseno-cad.txt (12.2 y 12.3), analisis-fea.txt (C2, 10,7 MPa, δ = 22,5 µm, Sy = 655 MPa), necesidades-especificaciones.txt (≤ 35 kg, ≤ 15 kg, FS ≥ 2) y HISTORIAL-CAMBIOS.md.

---

## 1. Requisitos que manda el diseño

Escala: ●● manda la elección · ● importa · – no aplica

| Pieza | Soldab. | Rigidez | Resist. | Desgaste | T° arco | Masa | Mecaniz. | Cond. eléc. |
|---|---|---|---|---|---|---|---|---|
| Cuerpo del soporte | – (no se suelda) | ●● (rótula ≤ 20 µm) | ● (FS ≥ 2, Estudio 1) | – | ● (junto a la oreja) | ●● | ●● (alojamiento Ø75 H7) | – |
| Brazos | ● | ● | ● | – | ●● | ● | ● | – |
| Espárragos | – | ● | ●● (rosca, apriete) | ● (rosca) | ● | – | ● | – |
| Pies punteables | ●● (se puntean a la oreja de acero) | – | ● (cordón) | – | ●● | – | ● | – |
| Centrador | – | ● (precisión) | – | ● (contacto con la barra) | – (se usa antes de soldar) | ● | ●● | – |
| Barra (mecanizado) | – | ●● (criterio que gobierna, §13) | ● | ●● (rótula y asiento) | ● | ● | ● | – |
| Porta-antorcha | – | ● | ● | ● (asiento 16×16) | ●● (a mm del arco) | ● | ●● | – |
| Carcasa caja 2 vel. | – | ● (alineación ejes) | ● | – | – (lejos del arco) | ●● | ●● | – |
| Acople motorreductor–barra | – | ● | ●● (par 37,5 N·m, chaveta) | ● | – | – | ● | – |
| Placa base y carro | – | ● | ● | ● (guía del carro) | – | ●● | ●● | – |
| Colector rotativo (anillo/contacto) | – | – | – | ●● (contacto deslizante) | ● | – | ● | ●● |

---

## 2. Candidatos y propiedades (con fuente)

| Material | Estado | Sy (MPa) | Su (MPa) | E (GPa) | ρ (g/cm³) | Otro | Fuente |
|---|---|---|---|---|---|---|---|
| ASTM A36 | laminado | ≥ 250 | 400–550 | 200 | 7,85 | soldable por todos los procesos (SMAW, GMAW) | ASTM A36/A36M; E y ρ: MatWeb |
| AISI 1045 | estirado en frío | 530 | 625 | 205 | 7,85 | maquinab. 55 % (ref. 1212) | MatWeb, *AISI 1045 cold drawn*; Budynas Tabla A-20 (630/530) |
| AISI 4140 | templado y revenido 650 °C | 655 | 758 | 207 ⚠ | 7,8 ⚠ | — | Budynas Tabla A-21 (ya usado en §13) |
| Al 6061-T6 | T6 | 276 | 310 | 68,9 | 2,70 | junto a una soldadura: 165 MPa ⚠ | ASM/MatWeb *Aluminum 6061-T6*; Aluminum Design Manual |
| Bronce SAE 660 (C93200) | colada continua | ≥ 138 | ≥ 241 | 100 | 8,91 | 12 % IACS; T máx 260 °C (500 °F) | ASTM B505; ficha Bunting / Kojako |
| Latón C36000 | según temple | 140–260 | 330–530 | 100 | 8,2 | 26 % IACS; maquinab. 100 (ref.) | MakeItFrom *UNS C36000* |
| Cobre C11000 (ETP) | — | ⚠ | ⚠ | ⚠ | ⚠ | ≈ 100 % IACS (referencia) | Copper Development Association ⚠ |

⚠ = **falta verificar en la fuente**:
- 4140: E y ρ los tomaría de Budynas Tabla A-5 (acero al carbono). ¿Tienes el libro a mano para confirmar 207 GPa y 7,8 g/cm³?
- 6061: el valor de 165 MPa junto a la soldadura lo cita Wikipedia a partir del *Aluminum Design Manual*; conviene confirmarlo en el ADM o no usarlo.
- C11000: no encontré una ficha confiable con Sy/Su/E. Solo se usa por su conductividad; ¿lo dejamos sin propiedades mecánicas o busco la ficha de la CDA?

---

## 3. Tabla de decisión y elección

Escala: ++ muy bueno · + bueno · 0 neutro · − malo · ✗ descarta

### 3.1 Cuerpo del soporte
| Criterio | Al 6061-T6 | ASTM A36 | AISI 1045 |
|---|---|---|---|
| Rigidez (E) | − (69 GPa) | ++ (200) | ++ (205) |
| Masa (ρ) | ++ (2,70) | − (7,85) | − (7,85) |
| Resistencia | + (276) | 0 (250) | + (530) |
| Mecanizado | ++ | + | + |
| Calor de la oreja | − | ++ | ++ |
**Elección: Al 6061-T6**, como ya está en el Estudio 1. El cuerpo no se suelda (los pies van atornillados con los espárragos) y ahorra masa frente a la especificación de 15 kg por módulo. **Condición:** si el Estudio 1 da un desplazamiento de la rótula > 20 µm, se cambia a A36.

### 3.2 Brazos
| Criterio | A36 | Al 6061-T6 | 1045 |
|---|---|---|---|
| Calor del punteo | ++ | ✗ | ++ |
| Rigidez | ++ | − | ++ |
| Costo/disponibilidad | ++ | + | + |
**Elección: ASTM A36.** Están junto a los pies que se puntean; el aluminio pierde resistencia cerca de una soldadura.

### 3.3 Espárragos
| Criterio | 1045 CD | A36 | 4140 |
|---|---|---|---|
| Resistencia de rosca | + (530) | 0 (250) | ++ (655) |
| Mecanizado | + | + | 0 |
| Costo | + | ++ | 0 |
**Elección: AISI 1045 estirado en frío** (o varilla roscada comercial; ver pregunta 3).

### 3.4 Pies punteables
| Criterio | A36 | 1045 | Al 6061-T6 |
|---|---|---|---|
| Soldabilidad con la oreja de acero | ++ | 0 (más carbono) | ✗ (no se suelda a acero) |
| Retiro con amoladora | ++ | + | — |
**Elección: ASTM A36.** El aluminio queda descartado: no se puede puntear a una oreja de acero.

### 3.5 Centrador
| Criterio | Al 6061-T6 | 1045 | Bronce SAE 660 |
|---|---|---|---|
| Masa | ++ | − | − |
| Mecanizado | ++ | + | ++ |
| Contacto con la barra cromada | + | 0 (raya) | ++ |
**Elección: Al 6061-T6.** Se usa antes de soldar, así que no recibe calor del arco.

### 3.6 Barra
| Criterio | 4140 T+R | 1045 CD |
|---|---|---|
| Rigidez | ++ (igual E) | ++ |
| Resistencia | ++ (655) | + (530) |
| Desgaste (rótula, asiento) | ++ (admite cromado/temple) | + |
| Coherencia con la TDG50 | ++ | − |
**Elección: AISI 4140 templado y revenido** (42CrMo cromado). Nota: la rigidez es igual en ambos aceros (E es casi el mismo), así que la ventaja del 4140 está en el desgaste y la resistencia, no en la flecha.

### 3.7 Porta-antorcha
| Criterio | 1045 CD | A36 | Al 6061-T6 |
|---|---|---|---|
| Cercanía al arco | ++ | ++ | ✗ |
| Ajuste en el asiento 16×16 | ++ | + | − (se marca) |
| Masa | − | − | ++ |
**Elección: AISI 1045 estirado en frío.** **Cambio respecto a la Tabla 10 actual** (que dice 6061-T6): trabaja a pocos milímetros del arco.

### 3.8 Carcasa de la caja de dos velocidades
| Criterio | Al 6061-T6 | A36 soldado |
|---|---|---|
| Masa | ++ | − |
| Mecanizado de alojamientos | ++ | 0 |
| Calor | + (lejos del arco) | ++ |
**Elección: Al 6061-T6.**

### 3.9 Acople motorreductor–barra
| Criterio | 1045 CD | 4140 | Al 6061-T6 |
|---|---|---|---|
| Resistencia a torsión (37,5 N·m, chaveta) | + | ++ | 0 |
| Costo/mecanizado | ++ | 0 | ++ |
| Aplastamiento en chavetero | + | ++ | − |
**Elección: AISI 1045 estirado en frío.**

### 3.10 Placa base y carro de avance
| Criterio | Al 6061-T6 | A36 |
|---|---|---|
| Masa | ++ | − |
| Mecanizado | ++ | + |
| Guiado | + (con tuerca de bronce comercial) | + |
**Elección: Al 6061-T6.**

### 3.11 Colector rotativo
| Criterio | Cobre C11000 | Latón C36000 | Bronce SAE 660 |
|---|---|---|---|
| Conductividad | ++ (≈100 % IACS) | + (26 %) | 0 (12 %) |
| Desgaste en contacto deslizante | 0 | + | ++ |
| Mecanizado | 0 | ++ | ++ |
**Elección:** anillo de contacto en **cobre C11000**, cuerpo y racores de gas en **latón C36000**, buje o escobilla en **bronce SAE 660**. Falta definir el aislante eléctrico entre el colector y la barra (pregunta 4).

**Dónde no conviene el aluminio:** pies (no se puntea a acero), brazos (calor del punteo), porta-antorcha (junto al arco). Se mantiene en piezas que no se sueldan y están lejos del arco.

---

## 4. LaTeX propuesto para 12.3 (reemplaza el texto y la Tabla 10)

```latex
\subsection{Materiales y apariencia}
Los materiales de las piezas de diseño propio se eligieron con los requisitos que impone cada función: soldabilidad en los pies que se puntean a la oreja, rigidez en la barra y en el cuerpo de los soportes, cercanía al arco en el porta-antorcha y conductividad eléctrica en el colector rotativo. Se compararon materiales de uso común en el medio: acero estructural ASTM A36 \cite{cad-ASTMA36}, acero AISI 1045 estirado en frío \cite{cad-MatWeb1045, fea-Budynas2019}, acero AISI 4140 templado y revenido \cite{fea-Budynas2019}, aluminio 6061-T6 \cite{cad-ASM6061T6}, bronce SAE 660 \cite{cad-ASTMB505} y latón C36000 \cite{cad-MakeItFromC36000}.

El aluminio 6061-T6 se empleó solo en las piezas que no se sueldan y que están alejadas del arco (cuerpo de los soportes, centrador, carcasa de la caja y placa base), donde su densidad, cerca de un tercio de la del acero, reduce la masa de los módulos. Se descartó en los pies, porque no se puede puntear a una oreja de acero; en los brazos, porque reciben el calor del punteo; y en el porta-antorcha, que trabaja a pocos milímetros del arco. En la barra, el AISI 4140 no aporta más rigidez que otro acero, ya que el módulo de elasticidad es prácticamente el mismo, pero sí mayor resistencia y una superficie apta para el cromado, como la barra de 42CrMo de la mandriladora tomada como modelo. Los componentes comerciales conservan los colores del fabricante, y las piezas de diseño propio se distinguen por el material asignado en SolidWorks.

\begin{table}[H]
\centering
\small
\caption{Materiales de las piezas de diseño propio. Fuente: Elaboración propia.}
\label{tab:materiales}
\begin{tabular}{@{} p{0.27\textwidth} p{0.22\textwidth} p{0.43\textwidth} @{}}
\toprule
\textbf{Pieza} & \textbf{Material} & \textbf{Justificación} \\
\midrule
Cuerpo del soporte & Al 6061-T6 & No se suelda; baja masa y buen mecanizado del alojamiento de la rótula ($S_y = 276$\,MPa) \\
Brazos & ASTM A36 & Reciben el calor del punteo; rígidos y de bajo costo ($S_y = 250$\,MPa) \\
Espárragos & AISI 1045 estirado en frío & Resistencia de la rosca regulable ($S_y = 530$\,MPa) \\
Pies punteables & ASTM A36 & Soldables a la oreja de acero con GMAW y fáciles de retirar con amoladora \\
Centrador & Al 6061-T6 & Se usa antes de soldar; liviano y mecanizable \\
Barra & AISI 4140 templado y revenido, cromado & Resistencia ($S_y = 655$\,MPa) y desgaste en la rótula y el asiento de 16$\times$16\,mm \\
Porta-antorcha & AISI 1045 estirado en frío & Trabaja junto al arco; ajuste firme en el asiento de 16$\times$16\,mm \\
Carcasa de la caja de dos velocidades & Al 6061-T6 & Lejos del arco; baja masa \\
Acople motorreductor--barra & AISI 1045 estirado en frío & Transmite el par de 37,5\,N\,m por chaveta \\
Placa base y carro de avance & Al 6061-T6 & Baja masa; la tuerca del husillo es de bronce comercial \\
Colector rotativo & Cobre C11000 (anillo), latón C36000 (cuerpo), bronce SAE 660 (buje) & Conductividad en el contacto, mecanizado del cuerpo y desgaste en el deslizamiento \\
\bottomrule
\end{tabular}
\end{table}
```

## 5. Entradas propuestas para referencias.bib (12-diseno-cad)

```bibtex
@techreport{cad-ASTMA36,
  author      = {{ASTM International}},
  title       = {{ASTM A36/A36M}: Standard Specification for Carbon Structural Steel},
  institution = {ASTM International},
  address     = {West Conshohocken, PA},
  year        = {2019}
}
@misc{cad-ASM6061T6,
  author       = {{ASM International} and {MatWeb}},
  title        = {Aluminum 6061-T6; 6061-T651 -- ASM Material Data Sheet},
  howpublished = {\url{https://asm.matweb.com/search/SpecificMaterial.asp?bassnum=ma6061t6}},
  note         = {Consultado el 04/11/2026}
}
@misc{cad-MatWeb1045,
  author       = {{MatWeb}},
  title        = {{AISI} 1045 Steel, cold drawn},
  howpublished = {\url{https://www.matweb.com}},
  note         = {Consultado el 04/11/2026}
}
@techreport{cad-ASTMB505,
  author      = {{ASTM International}},
  title       = {{ASTM B505/B505M}: Standard Specification for Copper Alloy Continuous Castings},
  institution = {ASTM International},
  address     = {West Conshohocken, PA},
  year        = {2018}
}
@misc{cad-MakeItFromC36000,
  author       = {{MakeItFrom.com}},
  title        = {{UNS} C36000 ({CW603N}) Free-Cutting Brass},
  howpublished = {\url{https://www.makeitfrom.com/material-properties/UNS-C36000-CW603N-Free-Cutting-Brass}},
  note         = {Consultado el 04/11/2026}
}
```
⚠ Los años de las normas ASTM (2019 y 2018) son la edición que suponía; confírmalos con la versión que tengas o los dejo sin año.

---

## 6. Efectos en otras secciones (no aplicados)
- §13, Estudio 1: el material del cuerpo (6061-T6) y de los pies (A36) **ya coincide**; no cambia.
- §12.2, Módulo E: si se acepta, añadir «porta-antorcha de acero AISI 1045».
- HISTORIAL-CAMBIOS.md: anotar el cambio del porta-antorcha (Al → 1045) cuando se aplique.

## Fuentes consultadas
- ASTM A36 (valores mínimos), vía Wikipedia/MatWeb: https://en.wikipedia.org/wiki/A36_steel
- ASM/MatWeb Al 6061-T6: https://quickparts.com/wp-content/uploads/2024/05/Aluminum-6061.pdf · Protolabs: https://www.protolabs.com/media/h54d0gnp/2026-026-cnc-material-data-sheet_aluminum-6061-t651_t6.pdf
- MatWeb AISI 1045 CD: https://www.scribd.com/doc/120642837/AISI-1045
- C93200 / ASTM B505: https://kojako.com/en/news/gunmetal-bronze-sae660-c93200.html · https://catalog.buntingbearings.com/item/-font-color-black-continuous-cast-solid-bars-font-/-font-color-black-c93200-sae-660-font-bronze-bars/b932s000003
- C36000: https://www.makeitfrom.com/compare/UNS-C36000-CW603N-Free-Cutting-Brass/UNS-C18900-Silicon-Copper
- 6061 junto a soldadura (ADM, vía Wikipedia): https://www.wikipedia.com/wiki/6061
