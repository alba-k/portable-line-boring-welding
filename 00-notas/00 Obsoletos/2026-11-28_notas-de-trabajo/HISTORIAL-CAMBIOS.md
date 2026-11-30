# Historial de cambios y recomendaciones

**Proyecto:** Mandriladora portátil y sistema de recargue por soldadura (IMT-311 Prototipado Rápido, UCB).
**Equipo:** Mauri Yeison Alba Rodríguez y Julio Constantino Sandi Vargas. **Docente:** Ing. Daniel Asturizaga.
**Período que cubre:** 25-10-2026 al 26-10-2026. **Punto de partida:** informe P1 (fase conceptual, nota 73,4 / 100).

Este archivo resume, en un solo lugar, todo lo que se modificó desde el informe P1, por qué se hizo y qué queda pendiente. El detalle técnico por sección sigue en [`MEJORAS.md`](MEJORAS.md) y la verificación de cada fuente en [`1-paper/referencias/notas-de-verificacion/verificacion-referencias.md`](../1-paper/referencias/notas-de-verificacion/verificacion-referencias.md).

---

## Índice

1. [Línea de tiempo](#1-línea-de-tiempo)
2. [Nueva estructura del informe](#2-nueva-estructura-del-informe)
3. [Verificación de referencias](#3-verificación-de-referencias)
4. [Cambios por sección](#4-cambios-por-sección)
5. [Criterios de redacción acordados](#5-criterios-de-redacción-acordados)
6. [Versiones del PDF](#6-versiones-del-pdf)
7. [Repositorio en GitHub](#7-repositorio-en-github)
8. [Carpeta fuentes-utilizadas](#8-carpeta-fuentes-utilizadas)
9. [Rúbrica configurable y estado del proyecto](#9-rúbrica-configurable-y-estado-del-proyecto)
10. [Cronograma interactivo](#10-cronograma-interactivo)
11. [Pendientes por confirmar](#11-pendientes-por-confirmar)
12. [Recomendaciones](#12-recomendaciones)
13. [Cómo subir este archivo a GitHub](#13-cómo-subir-este-archivo-a-github)

---

## 1. Línea de tiempo

| Fecha | Qué se hizo |
|---|---|
| 25-10-2026 | Revisión del proyecto anterior (`CAD-CAE-PROJECT/`), de las rúbricas P1 y P2, las diapositivas y el laboratorio. Resumen y plan de trabajo. |
| 25-10-2026 | Creación del esqueleto nuevo `Mandriladora/` (16 secciones) y migración completa del informe P1. |
| 25-10-2026 | Verificación de las 56 referencias del P1 y de las 31 fuentes del cuaderno de Gemini. Se eliminaron las inventadas. |
| 25-10-2026 | Compilación de prueba sin errores (44 referencias resueltas). PDF guardado como **v01**. |
| 26-10-2026 | Pulido de **01 Introducción** (borrador) y **02 Antecedentes** con fuentes nuevas verificadas en línea. |
| 26-10-2026 | Registro de redacción técnico-formal acordado con Yeison. |
| 26-10-2026 | Inicio de git, `.gitignore` y primer push al repositorio `alba-k/portable-line-boring-welding`. |
| 26-10-2026 | `fuentes-verificadas/` pasa a `fuentes-utilizadas/` con índice de las 50 fuentes citadas. |
| 26-10-2026 | README con el estado del proyecto frente a la rúbrica P2, `rubrica/estado.csv` y `actualizar-estado.ps1`. |
| 26-10-2026 | Cronograma interactivo con fases, hitos, tareas y semáforo. |

---

## 2. Nueva estructura del informe

**Antes (P1):** `project_main/main.tex` + `text/config.tex` + 13 archivos `.tex` en `text/`, imágenes en `image/image-N/` y un solo `referencias.bib` de 56 entradas.

**Ahora:**

```
Mandriladora/
├── Mandriladora.tex                  documento principal (preámbulo + \input de cada sección)
├── compilar-y-guardar-version.bat    compila y guarda vNN en versiones/
├── 00-resumen/ … 15-conclusiones-recomendaciones/
│   ├── <seccion>.txt                 texto de la sección
│   ├── referencias.bib               fuentes de esa sección (claves con prefijo)
│   └── recursos/                     figuras de esa sección
├── fuentes-utilizadas/               PDF de las fuentes e índice
├── rubrica/                          rúbricas P1/P2, estado.csv y script
├── versiones/                        PDF numerados (línea de tiempo)
├── librerias/
├── README.md                         portada y estado del proyecto
├── MEJORAS.md                        registro técnico de cambios
└── HISTORIAL-CAMBIOS.md              este archivo
```

**Decisiones y motivo:**

| Cambio | Motivo |
|---|---|
| Una carpeta por sección con `.txt`, `.bib` y `recursos/` | Permite que cada integrante trabaje en secciones distintas sin editar el mismo archivo. |
| 16 secciones (se agregan 12 CAD, 13 FEA, 14 Planos) | Son los criterios nuevos de la rúbrica P2 (piezas 15 %, ensamble 15 %, FEA 15 %, planos 10 %). |
| Una sola lista de **Referencias** a partir de los 16 `.bib` | El formato IEEE exige numeración única en todo el documento. |
| Claves con prefijo de sección (`intro-`, `antec-`, `busqext-`) | Se sabe de qué sección viene cada fuente y se evitan claves repetidas. Cada fuente vive en un solo `.bib`, aunque se cite en varias secciones. |
| Estilo `ieeetr` → `IEEEtran` | Ambos son IEEE, pero `IEEEtran` muestra URL y fecha de consulta. |
| `main.tex` + `config.tex` → un solo `Mandriladora.tex` | Se quitaron paquetes duplicados (`booktabs`), márgenes de 2,5 cm en A4, "Tabla" en vez de "Cuadro", `pgfplots` para gráficos de datos. |
| Imágenes renombradas sin espacios ni puntos (`solucion s1.1.jpeg` → `solucion-s1-1.jpeg`) | Esos caracteres rompen la compilación en LaTeX. |
| Imágenes sueltas pasan a figuras numeradas con título y "Fuente" | Lo pide el criterio de formato de la rúbrica. |
| Títulos en tipo oración ("Búsqueda externa de soluciones") | Norma de la RAE. |
| Se borraron comentarios de rúbrica y notas internas del código | Limpieza. |

---

## 3. Verificación de referencias

Se revisaron las **56 entradas** del `referencias.bib` del P1 (49 documentos distintos tras unir 5 duplicados) y las **31 fuentes** del cuaderno de Gemini.

### 3.1 Referencias eliminadas por ser inventadas (6 + 1)

| Clave antigua | Problema |
|---|---|
| Fernandez2021 | Ni el artículo ni la revista existen. |
| Gutierrez2019 | Ni el artículo ni la revista existen. |
| Mendez2020 | Ni el artículo ni la revista existen. |
| Rivas2018 | No aparece en ninguna base. |
| PatenteMecanizado2001 (US 6 283 682) | Ese número es una broca helicoidal de J. D. Plummer, no una mandriladora. |
| PatenteSoldadura2008 (US 7 417 202) | Ese número es una patente de interruptores electrónicos. |
| maqbol2024 | El sitio MasterMaQ/MaqBol está fuera de línea y no hay copia citable. Se quitó junto con la foto de la retroexcavadora. |

Del cuaderno de Gemini también se descartaron: `insitu_characterization2022` (DOI falso), `jigs_fixtures_intro` y `dispositivos_fijacion` (sin autor, editorial ni año).

### 3.2 Referencias corregidas (las más relevantes)

| Fuente | Corrección |
|---|---|
| Ulrich | Se reemplazó la 7.ª ed. en inglés (2020) por la **5.ª ed. en español (2013)**, que es la bibliografía oficial del curso. |
| Patente US 7 020 942 | Faltaba el inventor (Massimo Siracusa, Sir Meccanica). |
| Patente US 6 447 220 | Los inventores son D. L. Ricci y M. A. Gardzinski (no "Vanderpol"); estaba duplicada. |
| ASM Handbook Vol. 6A | Es de 2011 (no 2020), con sus editores y DOI. |
| Pahl y Beitz | 3.ª ed., Springer 2007, con los cuatro autores. |
| UNE-EN IEC 60974-1 | La versión vigente es de 2022, no 2021. |
| AWS D14.3:2019 | Se aclara que fue reemplazada por la **AWS D14.0:2024**. |
| Ley 1391 | Título oficial y reglamento DS 4579 (02-09-2021). |
| ICEX 2023 | Autora (C. Mirete García) y alcance: trata de maquinaria **agrícola**. |
| NTP 494 y NTP 7 | Se agregaron los autores del INSST. |
| Video Soldaduras SAM | Fecha real 03-04-2025 y título "Reparación de caballito para excavadora Caterpillar" (confirmado por Yeison). |
| Video Maucotools | Canal "Aemaq & Coppola Ltda.", https://youtu.be/nZJ67LVgspM (confirmado por Yeison). |
| Khavin 2023 | Título y páginas reales (análisis estático del husillo de una mandriladora móvil). |
| Marusich 2022 | Faltaba el volumen 7 y el nombre exacto de la revista. |

### 3.3 Duplicados unificados

Climax2022 = climax_bb5000 · Bortech2020 = climax_bw3000 · SirMeccanica2021 = sirmeccanica_catalogo · PatenteRicci2002 = US6447220 · ricci2002portable (Gemini) = busqext-US6447220.

### 3.4 Fuentes nuevas agregadas (todas verificadas en línea)

| Fuente | Sección | Para qué se usa |
|---|---|---|
| Ulrich y Eppinger, 5.ª ed. (2013) | 01 | Proceso de desarrollo de producto del curso. |
| Liou (2008) | 01 | Prototipo virtual (CAD/CAE). |
| Marusich 2022, Camputiz 2008, Saenz 2024 | 01 | Antecedentes de mandriladoras portátiles. |
| Holmberg et al. (2017) | 02 | Pérdidas por desgaste en minería (≈ 210 000 M€/año). |
| International Trade Administration (2026) | 02 | Producción nacional nula e importaciones 2022–2024 (datos del INE). |
| Ministerio de Desarrollo Productivo / SIIP (2021) | 02 | Santa Cruz recibe el 55 % de la maquinaria agrícola importada. |
| Maucotools (2026) | 02 | Mecanismo de ovalización y reparación in situ. |
| DS 4579 (2021) | 02 | Reglamento de la Ley 1391. |

**Estado actual:** 51 entradas en los `.bib` (01: 7, 02: 14, 07: 30); 50 fuentes citadas en el texto.

---

## 4. Cambios por sección

### 4.1 Migración (25-10-2026)

| Sección | Cambios |
|---|---|
| 00 Resumen | Estaba vacío y con el código roto (`begin{abstract}` sin `\`). Se redactó un borrador con palabras clave. |
| 01 Introducción | Se cambiaron las 4 citas inventadas por fuentes reales. |
| 02 Antecedentes | Se quitó la cita a MaqBol, se agregó el DS 4579 y la AWS D14.0:2024. Figuras con `[H]`. |
| 03 Problemática | Tenía una sola oración. Se amplió a un párrafo con pregunta de investigación y se incorporó el texto de `publico.tex` (beneficiarios), que existía pero no se incluía. |
| 04 Objetivos | Ortografía ("método", "selección", "módulos"). El objetivo 4 nombra el análisis por elementos finitos. |
| 05 Necesidades | Títulos de tabla más cortos. La encuesta (`survey-1.tex`) pasa a `recursos/encuesta.tex` como anexo. |
| 06 Descomposición funcional | "Fuente: Elaboración propia" en el diagrama. |
| 07 Búsqueda externa | Claves nuevas, se quitaron las 2 patentes falsas, rango de Sir Meccanica Ws Ø 22–1700 mm, la C40 evolucionó a la serie LBM, figura numerada de la patente US 7 020 942, unidades en la ecuación de rpm, tablas con `\toprule`/`\bottomrule`. |
| 08 Búsqueda interna | Objetivo de "Sujeción de herramienta" (faltaba), figuras con título y fuente. |
| 09 Exploración sistemática | Se quitó un `\centering` suelto que centraba el resto del texto. Frase que conecta con el filtrado. |
| 10 Filtrado | Error `\textitBrida` (rompía la compilación), modelos unificados en A–D, suma de ceros de D corregida, tabla con 8 columnas declaradas para 5, justificación de cada decisión. |
| 11 Evaluación | El texto decía que precisión y durabilidad pesaban más que la portabilidad, pero la tabla da 35 % a la portabilidad. Se ajustó el texto a la tabla y se justificó con la encuesta (83,3 % prefiere un equipo portátil). |
| 12–14 CAD, FEA, planos | Secciones nuevas, vacías con `% PENDIENTE`. |
| 15 Conclusiones | Decía "7 operadores" y la encuesta tiene 6. Se agregaron recomendaciones y los espacios para los objetivos 3 a 5. |

### 4.2 Pulido (26-10-2026)

**01 Introducción** (aplicada como borrador; se cierra cuando estén CAD, FEA y planos):
- Estructura de embudo: mundo → Bolivia → Santa Cruz → alojamiento del pasador → propuesta.
- El método de cinco pasos **genera** conceptos; la **selección** se hace con las matrices de filtrado y evaluación (diapositivas 4 y 5). Antes decía lo contrario.
- Se define el alcance: CAD de piezas y ensamble, FEA y planos. El prototipo físico queda fuera.
- Se quitó lo que repetía los Antecedentes, se moderó la promesa de resultados y se agregó el párrafo de organización del documento.

**02 Antecedentes** (aplicada):
- Cinco subsecciones de lo general a lo particular: desgaste en la maquinaria pesada → parque de maquinaria en Bolivia y Santa Cruz → ovalización de alojamientos → reparación por recargue y mandrinado → limitaciones del recargue manual.
- Datos propios de la encuesta (100 % de los operadores reporta paradas de más de 24 h), como pide la rúbrica ("problema fundamentado mediante los antecedentes").
- Ecuación numerada del aporte térmico HI = η·V·I/v con unidades (Kou). La versión anterior omitía la corriente.
- Figuras nuevas: gráfico de importaciones 2022–2024 (pgfplots) y Fig. 1 de la patente US 6 295 707 B1. Se quitó la foto de la retroexcavadora.
- Cada figura se menciona en el texto.
- La AWS D14 pasa de "regula la reparación" a "referencia de calidad". La Ley 1391 se usa como evidencia de la importación de maquinaria. Se corrigió "distorsión de la ZAC" (se distorsiona la pieza; en la ZAC cambia la microestructura).
- Frase de cierre que da paso a la Problemática.

---

## 5. Criterios de redacción acordados

Indicados por Yeison el 26-10-2026; se aplican a todo el informe.

- **Registro técnico-formal de ingeniería:** ni coloquial ni rebuscado.
- **Nombrar el mecanismo concreto** en vez de palabras ambiguas:

| Evitar | Usar |
|---|---|
| falla(s), daño, averiado | desgaste, ovalización, pérdida de geometría, deterioro |
| dependencia | "proviene de la importación", "el propio Estado reconoce esta condición" |
| "caro y lento" | "costos de importación elevados y plazos de reposición prolongados" |
| "a mano", "a pulso" | "de forma manual", "depende de la destreza del soldador" |
| "En otros países" | "En la industria internacional … in situ" |

- **Introducción en embudo:** de lo general a lo particular.
- **Figuras:** numeradas, citadas en el texto, con "Fuente: …" (o "Elaboración propia").

---

## 6. Versiones del PDF

- Cada versión compilada se guarda en `versiones/Mandriladora_vNN_AAAA-MM-DD.pdf`.
- Se genera con doble clic en `compilar-y-guardar-version.bat` (usa el MiKTeX de la PC; busca el siguiente número libre).
- La tabla "Historial de versiones del PDF" está al final de `MEJORAS.md`.

| Versión | Fecha | Contenido |
|---|---|---|
| v01 | 25-10-2026 | Informe P1 migrado al esqueleto nuevo, antes del pulido. |
| v02 | *por generar* | Debe incluir la Introducción y los Antecedentes pulidos. |

---

## 7. Repositorio en GitHub

- **URL:** https://github.com/alba-k/portable-line-boring-welding (rama `main`, colaborador: Julio).
- Se sube con el git de la PC de Yeison desde la terminal de VS Code.
- `.gitignore`: deja fuera los auxiliares de LaTeX (`.aux`, `.bbl`, `.log`, `.toc`, etc.), `*.tmp` y el `Mandriladora.pdf` de la raíz. Los PDF de `versiones/` sí se suben.
- Commits: `ab79d05` versión inicial (subido) · `fd39a50` fuentes utilizadas completas · `5000042` README y rúbrica.
- **Atención:** al 26-10-2026 los dos últimos commits **todavía no están en GitHub** (`git status` dice *ahead 2*); el push se cortó por la red. Ver la recomendación 12.1 antes de subirlos.
- En PowerShell, las rutas con `[MT-211]` necesitan `-LiteralPath`, porque los corchetes son comodines.

---

## 8. Carpeta fuentes-utilizadas

Antes se llamaba `fuentes-verificadas/`. Contiene:

- **PDF guardados:** las 4 patentes (US 6 295 707, US 6 447 220, US 7 020 942, US 8 304 680), Ulrich 5.ª ed., Liou 2008 y las diapositivas 4 y 5 del curso en `material-del-curso/`.
- **`README.md`:** índice de las 50 fuentes citadas, en cuatro grupos: PDF guardados, PDF libres por descargar (con el nombre de archivo a usar), páginas web y videos, y libros/normas de pago (solo enlace o DOI).
- **`descargar-fuentes.ps1`:** baja los PDF libres que faltan.
- **`notas-de-verificacion/`:** `verificacion-referencias.md`, `fuentes-cuaderno.bib` y la lista de enlaces.

---

## 9. Rúbrica configurable y estado del proyecto

- `rubrica/` tiene las rúbricas P1 y P2 en PDF, `estado.csv` y `actualizar-estado.ps1`.
- `estado.csv` (separador `;`): `parte;criterio;peso;avance;inicio;fin;seccion;falta`. Se edita con Excel o VS Code.
- `actualizar-estado.ps1` calcula el avance ponderado frente al esperado según la fecha (más de 10 puntos de diferencia = adelantado o atrasado) y reescribe el README entre `<!-- ESTADO:INICIO -->` y `<!-- ESTADO:FIN -->`.
- Uso, desde la carpeta Mandriladora: `& .\rubrica\actualizar-estado.ps1`
- **Estado al 26-10-2026:** informe 22,8 % ponderado; práctica 0 %. CAD, FEA y planos (55 % del informe y 100 % de la práctica) aún no empiezan.
- El script no se probó en Windows (el entorno de Claude no tiene PowerShell). Si da error, enviar el mensaje.

---

## 10. Cronograma interactivo

- **Enlace:** https://claude.ai/artifact/4GAodZmQWr2Qh4jfRMdxkY
- Basado en el cronograma del equipo: 32 actividades por fases, responsables (Mauri, Julio o ambos), fechas y % de avance editable en cada fila.
- Semáforo: verde al día, amarillo si faltan 2 días o menos o va 10 puntos atrasada, rojo si vence hoy o está vencida, gris por iniciar.
- **Hitos:** revisión 04-11-2026 · entrega de la 2.ª parte 20-11-2026 · habilitaciones 27-11-2026.
- Se guarda un historial de cada cambio de avance con nota y autor.

---

## 11. Pendientes por confirmar

Marcados en los `.txt` con `% POR REVISAR`, `% POR CONFIRMAR` o `% PENDIENTE`.

| # | Sección | Qué falta | Quién |
|---|---|---|---|
| 1 | 05 | La tabla de necesidades dice que 7 de 8 técnicos usan 220 V (87,5 %) y la de especificaciones dice 6 de 8. Unificar con la encuesta. | Equipo |
| 2 | 07 | El rango Ø 45–600 mm de Maucotools no aparece en su web. Confirmar con su catálogo o quitarlo. | Equipo |
| 3 | 11 | El Modelo AD se fija con soldadura y recibe 3/5 en portabilidad (el criterio de mayor peso, 35 %). Justificarlo o revisar la fijación en el CAD. | Equipo |
| 4 | 02 | Confirmar si la AWS D14.0 cubre también la reparación (cláusula de alcance). Si no, queda como "referencia de calidad". | Equipo |
| 5 | 00 | El resumen es un borrador; rehacerlo al final. | Equipo |
| 6 | 12–15 | CAD, FEA, planos y conclusiones de los objetivos 3 a 5. | Equipo |
| 7 | P2 | El docente anunció cambios a la rúbrica P2. Confirmar la versión vigente. | Equipo |
| 8 | 02 | Si consiguen una foto propia de un taller, se agrega como "Elaboración propia". | Opcional |

---

## 12. Recomendaciones

### 12.1 Urgentes

1. **Poner el repositorio en privado antes del próximo push.** Los commits pendientes incluyen los PDF de Ulrich 5.ª ed., Liou y las diapositivas del curso, que tienen derechos de autor. Si el repo sigue público, cualquiera los puede descargar. Se cambia en GitHub: *Settings → General → Danger Zone → Change visibility → Private*. Julio sigue teniendo acceso como colaborador. La otra opción es sacarlos del repo con `git rm --cached` y agregarlos al `.gitignore`.
2. **Generar la v02** con `compilar-y-guardar-version.bat` y anotarla en la tabla de versiones de `MEJORAS.md`.
3. **Borrar los archivos temporales** que quedaron y que ya no se usan:
   - `01-introduccion/referencias-nuevas.tmp` (el `.gitignore` ya lo excluye)
   - `02-antecedentes/recursos/referencias-nuevas.bib.txt` (este **sí** está en git)
   - `02-antecedentes/recursos/retroexcavadora-mantenimiento.png` (la figura ya no se usa)

   Para los dos últimos: `git rm "02-antecedentes/recursos/referencias-nuevas.bib.txt" "02-antecedentes/recursos/retroexcavadora-mantenimiento.png"`

### 12.2 Del informe

4. **Seguir el pulido en orden:** 03 Problemática → 04 Objetivos → 05–11. Ajustar los objetivos específicos al alcance real (CAD, FEA, planos; sin prototipo físico).
5. **Reforzar los criterios con nota baja en P1:** exploración sistemática (P1: 5) y generación de conceptos (P1: 3).
6. **Resolver la portabilidad del Modelo AD antes de modelar.** Es la incoherencia más visible y afecta directamente al CAD: si la fijación por soldadura se mantiene, hay que justificar el puntaje; si se cambia por una fijación mecánica (brida o abrazadera), el concepto queda coherente con el criterio de mayor peso.
7. **Título del informe:** hoy menciona solo el recargue. Propuesta: *Diseño CAD/CAE de una máquina portátil semiautomatizada para el mandrinado y recargue de alojamientos de pasadores de maquinaria pesada*.
8. **Holmberg (2009)** respalda el desgaste por abrasión en general, no la ovalización de alojamientos. La tesis de Saenz (2024) puede ser mejor fuente para ese punto.
9. **Cerrar la Introducción y el Resumen al final**, cuando haya resultados de CAD y FEA.

### 12.3 Del trabajo práctico (P2)

10. **Definir la lista de piezas del Modelo AD y repartirla** entre los dos integrantes (barra de mandrinar, soportes y rodamientos, motor y transmisión por correa, brida, sistema de avance, antorcha).
11. **Elegir pronto las piezas para el FEA:** la barra de mandrinar (flexión y torsión) y los soportes. Definir cargas, sujeciones y material con datos del catálogo de referencia.
12. **Cuidar los requisitos de la práctica:** croquis totalmente definidos, material y color en cada pieza, configuraciones en las piezas fundamentales, ensamble con movimiento y vista explosionada.
13. **Planos** con las normas de clase y el carimbo personalizado.

### 12.4 De organización

14. Cada uno trabaja en secciones o piezas distintas para no editar el mismo archivo a la vez. Siempre `git pull` antes de empezar y `git push` al terminar.
15. Actualizar `rubrica/estado.csv` y correr el script cada vez que avance una etapa, y el % en el cronograma.
16. Anotar cada cambio relevante en `MEJORAS.md` (técnico) y en este archivo (resumen).

---

## 13. Cómo subir este archivo a GitHub

En la terminal de VS Code, dentro de la carpeta `Mandriladora`:

```powershell
git add HISTORIAL-CAMBIOS.md
git commit -m "Historial de cambios y recomendaciones"
git push
```

Este push sube también los dos commits que quedaron pendientes. **Antes, pon el repositorio en privado** (recomendación 12.1). Si sale *Failed to connect* o *Connection was reset*, repite `git push`: es la red, no el repositorio.

---

## Reorganización de carpetas (01-11-2026)

La carpeta Mandriladora se ordenó por áreas. Las rutas citadas en las entradas anteriores corresponden a la estructura vieja. Equivalencias:

| Antes | Ahora |
|---|---|
| `paper/` (`.tex`, secciones 00–15, `versiones/`, `.bat`) | `1-paper/` |
| `paper/README.md`, `paper/.gitignore` | `README.md`, `.gitignore` (raíz) |
| `CONTEXTO_1…`, `HISTORIAL-CAMBIOS.md`, `MEJORAS.md` | `00-notas/` |
| `sugerencias/`, `propuestas/` | `1-paper/00-notas/` |
| `fuentes-utilizadas/` | `1-paper/referencias/` |
| `fuentes-utilizadas/material-del-curso/` | `4-clases-referencias/material-del-curso/` (excluido de git) |
| `diseno-detalle/ESPECIFICACION-MODULOS.md`, `BOM.csv` | `2-solidworks/00-notas/` |
| `diseno-detalle/CASOS-DE-CARGA.md`, `casos_de_carga.py` | `2-solidworks/analisis-fea/` |
| `planificacion/` | `3-planificacion/00-notas/` |
| `rubrica/` | `3-planificacion/rubrica/` |
| `cronograma-mandriladora.html`, `cronograma-datos.json` | `3-planificacion/cronograma/` |

- Nada se borró. Lo sobrante está en `_to_delete/`: la copia duplicada `Cronograma Mandriladora.html`, un `.tmp`, carpetas vacías y los auxiliares de una compilación de prueba fallida.
- `actualizar-estado.ps1` ahora sube dos niveles para encontrar `README.md`. Se corrigieron las rutas en README, sugerencias, propuestas, planes y ESPECIFICACION-MODULOS.
- `.gitignore` está en la raíz y excluye `/1-paper/Mandriladora.pdf`, `/4-clases-referencias/material-del-curso/` y `/_to_delete/`.
- Nuevo `4-clases-referencias/INDICE.md`: el material de la materia (Bibliografia, Laboratorio, PracticeLaboratory, Slide, SolidworksClass) **no se movió**.
- Colores de responsables en el cronograma: Mauri morado, Julio turquesa, ambos gris.
- Prueba de rutas del informe: 0 errores, 0 archivos faltantes y 0 citas indefinidas (con `english`/`unsrt` provisionales, porque la máquina de prueba no tiene babel-spanish ni IEEEtran). Compilación definitiva con MiKTeX el 01-11-2026 (`1-paper/versiones/Mandriladora_v02_2026-11-01.pdf`): 63 páginas, 0 errores y 0 advertencias, igual que antes de reorganizar.


## Estructura de carpetas CAD y codificación de planos (01-11-2026)

- Según la clase grabada del docente, se creó `2-solidworks/2112nn-Mandriladora/` con `00 Obsoletos`, `01 Implantacion` (`01 Obra civil`), `02 Planos` (`01 Planos PDF`, `02 Planos cliente`), `03 Diseno 3D` (`01 Estudio 3D`) y `04 Componentes` (7 subcarpetas por tipo según el BOM). Cada nivel tiene su `00 Obsoletos`.
- Nueva guía `2-solidworks/00-notas/CODIFICACION-Y-CARPETAS.md`: código `2112nn-TT-ZZCC Rnn`, tipos 15/20/21/30/31, zona 10, contador 00 = conjunto general, revisiones y propiedades del carimbo.
- Las carpetas vacías `2-solidworks/piezas/`, `2-solidworks/ensambles/` y `1-paper/planos/` se movieron a `_to_delete/carpetas-vacias-01-11/`.
- Archivos `.gitkeep` en las carpetas vacías para que git las suba.
- Pendiente: código de grupo `nn`.

## Cronograma (02-11-2026)

- Revisado con Mauri el 02-11: 1.2 Problemática 100 % y 1.3 Objetivos 90 % (falta el resumen con cifras [XX]). Se sigue usando el cronograma web de siempre (https://claude.ai/artifact/2b4WAJL5J161J4YnYhmkBP); el avance revisado se escribe ahí a mano, porque Claude no puede editarlo desde esta sesión.
- Notas de la P1 guardadas en `3-planificacion/rubrica/NOTAS-P1.md`.

- 03/11/2026: Sección 8, S4 (transportar material para soldadura): ilustraciones alt-s4-1 a alt-s4-6 generadas en Gemini a partir de los esquemas de referencia (00-notas/propuestas/08/referencias-s4/) y guardadas en 08-busqueda-interna/recursos/. S4.3, S4.4 y S4.5 recortadas. Vista previa compilada: 64 páginas, 0 errores. Llevamos 24/30 ilustraciones.

- 03/11/2026: Sección 8, S5 (controlar el proceso): ilustraciones alt-s5-1 a alt-s5-6 generadas en Gemini a partir de los esquemas de referencia (00-notas/propuestas/08/referencias-s5/), recortadas y guardadas en 08-busqueda-interna/recursos/. Sección 8 completa: 30/30 ilustraciones.

- 03/11/2026: Revisión con el video TDG50 (00-notas/revision-video/). Sección 4, objetivos específicos 3, 4 y 5 reescritos: antorcha MIG integrada en la barra (obj. 3), "soporte del lado de la transmisión" en lugar de "placa portarrodamiento" (obj. 4) y "mecanismo de avance" de 1 a 5 mm por vuelta (obj. 5). Decidido: dos motores (giro y avance), colector MIG detrás de la caja, barra en voladizo para soldar.
- 03/11/2026: Sección 5: se agregó la justificación de GMAW frente a GTAW (material de aporte continuo) en el párrafo de especificaciones objetivo (R8).
- 03/11/2026: Sección 4, ajuste de redacción: obj. 3 "antorcha de alambre continuo montada en la barra", obj. 4 "soporte del lado motriz", obj. 5 "desplace la barra entre 1 y 5 mm por cada vuelta, de forma uniforme y coordinada con su giro". Propuesta para Sección 12: motorreductor comercial para el giro.
- 03/11/2026: Sección 4, objetivos generalizados: obj. 3 vuelve a "con materiales y componentes comerciales" (sin detalle de antorcha); obj. 4 "mediante análisis CAE" (el contraste con el cálculo analítico queda para la Sección 13).
- 04/11/2026: Sección 6, bloques S1, S2, S3 y S5 redactados como funciones (sin describir la solución). S2 ya no dice "dos cadenas independientes".
- 04/11/2026: Sección 7: párrafo de York (antecedente del accionamiento; disposición según TDG50), fila TDG50 Plus en la Tabla 3, figura nueva fig:tdg50 (render del video, 07-busqueda-externa/recursos/tdg50-render.png) y 4 referencias nuevas (Proline x3, video DTH).
- 04/11/2026: Sección 7: fila "Mandriladora portátil y sistema de recargue" sin raya ni negrita y con el diseño nuevo (dos motores, soportes soldados en ambas orejas, centrador rápido, antorcha de alambre continuo); párrafo de GTAW cerrado con la elección de GMAW.
- 04/11/2026: Sección 7, párrafo bajo la Tabla 3: se toma la TDG50 (Figura 10) como modelo de diseño; el mecanismo se detalla en la Sección 12.
- 04/11/2026: Sección 7: se quitó de la Tabla 3 la fila de nuestra máquina (la tabla compara solo equipos comerciales) y "frente al diseño propuesto" del título de la tabla.
- 04/11/2026: Sección 7.7: avance mecánico de la TDG50 (0-0,5 mm/rev); el paso de recargue lo supera y requiere accionamiento propio; ecuación nueva del giro en recargue n_r = v_s/(pi D) que justifica 0,3-3,2 rpm.
- 04/11/2026: Sección 7.8: siete lecciones; nueva "Centrado de la barra antes de fijar los soportes" (centrador rápido de la TDG50); colector rotativo en el extremo de la barra del lado de la unidad motriz. "Rotación y avance independientes" sin cambio (coincide con los dos motores).
- 04/11/2026: Sección 8: 8.1 menciona el centrado previo con centrador rápido; S1.5 reescrita (soporte con rodamiento de brida y brazos soldados); imagen vieja alt-s1-5.png movida a _to_delete/s08-alt-s1-5-patines/ y prompt nuevo en PROMPTS-GEMINI-CHAT.md con referencias del video en referencias-s1/; 8.2 aclara que el avance va con husillo y motor propio; S2.2 motorreductor en el extremo de la barra (como la TDG50); S3.2 incluye alojamiento en la propia barra y ajuste con calibre; S5.4 sin mención a TIG.
- 04/11/2026: Sección 8, Figura S1.5 rehecha en Gemini (soporte con rodamiento y brazos soldados) y guardada como alt-s1-5.png.
- 04/11/2026: Sección 8, Figura S3.2 rehecha en Gemini (cuchilla en agujero transversal de la barra con calibre); pie actualizado; imagen anterior (bloque) en _to_delete/s08-alt-s3-2-bloque/.
- 04/11/2026: Sección 9: el servomotor con reductor planetario pasa a viable (compacto, regulable; existen versiones BLDC con driver monofásico, cita Oriental Motor BMU); el paso a paso se descarta solo para el giro y se usa en el avance; 162 combinaciones; subfuncion2.png corregida (AC, monofásico, servomotor en azul) y tabla-combinacion-general.png regenerada (servomotor en la columna 2). Sección 10: el Modelo C usa el servomotor (regla 3: cada opción viable en al menos un concepto). Imágenes anteriores en _to_delete/s09-imagenes-antes-04-11/.
- 04/11/2026: Sección 9: los 5 árboles y la tabla de combinación pasan de imágenes PNG de colores a TikZ en blanco y negro (estilo LaTeX), con leyenda; descartadas = fondo gris y borde discontinuo. Generador en 1-paper/00-notas/propuestas/09/; PNG anteriores en _to_delete/s09-png-reemplazados-por-tikz/.
- 04/11/2026: Sección 9: árboles rehechos con el estilo de las diapositivas del docente (Ulrich): árbol horizontal con nodos circulares, alternativas agrupadas por clase y ramas tachadas para las descartadas; tabla de combinación con columnas separadas por líneas, cajas con sombra y líneas que unen los fragmentos.
- 04/11/2026: Sección 9: se quitó el Modelo AD de la tabla de combinación general (aparece recién en la Sección 10); el texto lo aclara. Cortes de palabra en la Tabla 4 (Motor-reductor, Micro-controlador, Ali-mentador).
- 04/11/2026: Sección 9: se quitó la frase sobre el Modelo AD; el párrafo solo explica la tabla de combinación general.
- 04/11/2026: Secciones 9, 10 y 11: concepto AD formado solo con A y D: Modelo D → servomotor con reductor planetario + bloque con asiento ranurado; Modelo C → cabezal de arrastre con chavetas; AD = soldadura (A y D), servomotor/BLDC (D), bloque ranurado (D), cadena portacables con el cable-manguera (A), PLC (D). Se actualizan la Tabla 5, las descripciones de C y D, el párrafo tras la Tabla 6, la recombinación, la Figura 46 (trayectorias C y D) y dos frases de la Sección 11 (sin brida ni correa). Respaldo en _to_delete/antes-AD-A-D-2026-11-04/.
- 04/11/2026: Secciones 8, 9 y 10: la alternativa S3.2 "Bloque con asiento transversal ranurado" pasa a llamarse "Asiento transversal en la barra (con tornillo de bloqueo)", sin bloque, como en el video. Cambia el título y texto de S3.2, el árbol, la Tabla 4 y la Figura 46 de la Sección 9, y la Tabla 5, los Modelos B y D y la recombinación del AD en la Sección 10. Respaldo en _to_delete/antes-renombre-S3-2-2026-11-04/.
- 04/11/2026: Sección 9 (controlar velocidad y alcance): el descarte de "finales de carrera y potenciómetro" reconoce que es el mando de la TDG50 y basta para mandrinar, pero no coordina giro, avance y arco en el recargue; se añade la frase de opciones conservadas (PLC, VFD, microcontrolador). Se mantiene el PLC en el AD. Respaldo en _to_delete/antes-S9-control-2026-11-04/.
- 04/11/2026: Sección 9: se quitó la frase "Se conservan el PLC con HMI táctil, el variador..." al final de 9.1.5 (innecesaria).
- 04/11/2026: Sección 10, matriz de filtrado: B precisión 0→− (coherente con la Sección 11), C manejo −→0 y C manufactura 0→− (por el cabezal y el alimentador); sumas y neta de B (+2→+1). Se añade un párrafo que justifica las calificaciones. Respaldo en _to_delete/antes-S10-matriz-2026-11-04/.
- 04/11/2026: Secciones 8 a 11: el AD toma el motorreductor monofásico del Modelo A (como la unidad motriz de la TDG50; con BLDC y driver de 220 V para regular velocidad) y el conduit del Modelo D; se elimina la cadena portacables del AD (el colector rotativo resuelve el giro y la manguera absorbe los 280 mm de avance). El Modelo D vuelve a motor AC con correa dentada. S2.2 admite motor de inducción o BLDC. Figura 46, Tabla 5, recombinación y justificación de la Sección 11 actualizadas. Respaldo en _to_delete/antes-AD-motorreductor-2026-11-04/.
- 04/11/2026: Secciones 9 y 10: intercambio en S4: el Modelo A usa cable-manguera (conduit) y el B la cadena portacables; A y D comparten soldadura y conduit, y el AD toma el conduit de ambos. Revisión de coherencia: el VFD del Modelo A pasa a "de entrada monofásica" (regula el motorreductor desde 220 V) y la correa del Modelo D cambia la velocidad con la relación de poleas. Figura 46 y Tabla 5 actualizadas. Respaldo en _to_delete/antes-S4-AyB-2026-11-04/.
- 04/11/2026: Sección 10: se agregan esquemas generales en TikZ (estilo croquis, sin colores) de los Modelos A, B, C y D (Figuras 47–50) y del concepto mejorado AD (Figura 51), como en las diapositivas 4–7 y 16 del docente; frases de referencia en 10.1 y 10.3. Generador en 00-notas/propuestas/10/generar_10_tikz.py. Respaldo en _to_delete/antes-S10-esquemas-2026-11-04/.
- 04/11/2026: Sección 11 reescrita según las diapositivas 19–23 del docente: regla única de importancia (≥80 % → 5; 60–79 % → 4; sin encuesta → 3), necesidades N1, N2, N3 y N6 vinculadas a cada criterio; manejo sube a 5 (6/6 operadores); pesos 24/24/24/14/14 %; N4, N5, N7 y N8 como requisitos no ponderados; escala de calificación definida; fila ¿Continuar? (No / Desarrollar); justificación de los cinco criterios con el AD actual (motorreductor, asiento en la barra, soportes punteados); sensibilidad con pesos iguales (4,20 vs 3,60) y con los de P1 (4,05 vs 3,80), umbral de portabilidad 37 %; nueva subsección de reflexión. Totales: AD 4,14, B 3,72 (actualizados en Resumen y Conclusiones). Respaldo en _to_delete/antes-S11-reescrita-2026-11-04/.
- 04/11/2026: Sección 11.4: se agrega la figura del concepto AD seleccionado (indica qué aporta A, qué aporta D y qué comparten) y se la cita en el texto. Respaldo en _to_delete/antes-S11-figAD-2026-11-04/.
- 04/11/2026: Resumen: el concepto seleccionado se describe con el AD nuevo (soportes con brazos punteados, motorreductor monofásico 220 V con regulación de velocidad en el extremo de la barra, asiento transversal para cuchilla o antorcha MIG, cable-manguera con colector rotativo, PLC con HMI; 4,14 frente a 3,72). FEA: "de los soportes y de la barra". [XX] sin cambio. Respaldo en _to_delete/antes-resumen-2026-11-04/.
- 04/11/2026: Sección 12 (bloque 2): Tabla 9 y párrafo 12.1 con el AD nuevo (soportes con brazos punteados y centrador; motorreductor BLDC 220 V con caja de dos velocidades; avance con husillo y motor paso a paso; asiento transversal en la barra para cuchilla o porta-antorcha; antorcha MIG con cable-manguera y colector rotativo; PLC, HMI y drivers). Potencia del motor: por definir. Respaldo en _to_delete/antes-S12-2026-11-04/.
- 04/11/2026: Bloques 3 a 6 aplicados al reconectar: Sección 12 (parámetros sin par de 49 N·m y carrera por definir; módulos A–E con el AD nuevo; Tablas 10 y 11; ensamble; masa [XX]), Sección 13 (par de 37,5 N·m como dato de partida; pieza crítica = soporte del lado motriz con cargas [XX]; caso en voladizo; cordones de punteo [XX]), Sección 14 (normas y lista de planos nueva) y Sección 15 (conclusiones 2–4 y recomendaciones 3–5 sin correa, brida, TIG ni patines). Respaldo en _to_delete/antes-S12-S15-bloques3a6-2026-11-04/.
