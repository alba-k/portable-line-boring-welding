# Registro de mejoras: del informe P1 al nuevo esqueleto

Fecha: 25-10-2026. Origen: `CAD-CAE-PROJECT/project_main/` (informe P1).
El contenido técnico se mantiene. Solo se corrigieron errores, se ordenó el texto y se cambiaron las referencias por fuentes verificadas.
En los `.txt`, las notas `% POR REVISAR`, `% POR CONFIRMAR` y `% PENDIENTE` marcan lo que tienen que decidir ustedes.

## General

- **Estructura nueva:** cada sección tiene su `.txt`, su `referencias.bib` y su carpeta `recursos/`. `Mandriladora.tex` reúne todas las secciones y arma **una sola lista de "Referencias"** a partir de todos los `.bib`.
- **Estilo de citas:** se pasa de `ieeetr` a `IEEEtran`. Ambos son IEEE, pero `IEEEtran` también muestra las URL y las fechas de consulta.
- **Referencias:** se eliminaron las 6 inventadas, se corrigieron los datos erróneos y se unificaron los duplicados (detalle en `fuentes-utilizadas/notas-de-verificacion/verificacion-referencias.md`). Las claves llevan el prefijo de su sección (`intro-`, `antec-`, `busqext-`). Cada fuente aparece en un solo `.bib`, aunque se cite en varias secciones.
- **Figuras:** se copiaron a `recursos/` de cada sección, con nombres sin espacios ni puntos (por ejemplo, `solucion s1.1.jpeg` pasó a `solucion-s1-1.jpeg`), porque esos caracteres hacen fallar a LaTeX. Las imágenes que estaban sueltas con `\begin{center}` ahora son figuras con título y "Fuente".
- **Preámbulo:** se juntaron `main.tex` y `config.tex` en un solo `Mandriladora.tex`. Se quitaron paquetes repetidos (`booktabs` estaba dos veces), se activaron márgenes de 2,5 cm en A4 y las tablas se llaman "Tabla" en vez de "Cuadro".
- **Títulos:** todos los encabezados quedaron en tipo oración ("Búsqueda externa de soluciones" en vez de "Búsqueda Externa de Soluciones"), como pide la RAE.
- **Limpieza:** se borraron los comentarios de la rúbrica y las notas tipo "Repite esta figura…" que habían quedado en el código.

## Por sección

| Sección | Mejoras |
|---|---|
| 00 Resumen | Estaba vacío y con el código roto (`begin{abstract}` sin `\`). Se redactó un **borrador** a partir del contenido actual, con palabras clave. Hay que completarlo cuando estén CAD, FEA y planos. |
| 01 Introducción | Se cambiaron las 4 citas inventadas por fuentes reales: ICEX, Lincoln/Kou, Marusich 2022, Camputiz 2008, Saenz 2024 y Schijve. Se agregó una oración sobre los antecedentes de mandriladoras portátiles. Redacción más directa. |
| 02 Antecedentes | Se quitó la cita a MaqBol (no existe) del pie de la foto de la retroexcavadora. Se agregó el DS 4579 junto a la Ley 1391. Se mencionó que la AWS D14.3 fue reemplazada por la D14.0:2024. Se cambió `[h]` por `[H]` para que las figuras no se muevan. |
| 03 Problemática | Tenía una sola oración. Se amplió a un párrafo usando solo lo que ya dicen los antecedentes, y se agregó una **pregunta de investigación**. Se incorporó el texto de `publico.tex` (beneficiarios), que existía pero no se incluía en el informe. |
| 04 Objetivos | Ortografía ("metodo", "seleccion", "modulos"). En el objetivo 4 se nombra el método (análisis por elementos finitos). |
| 05 Necesidades | Títulos de tabla más cortos. La encuesta en LaTeX (`survey-1.tex`, la versión más completa) se copió a `recursos/encuesta.tex` para usarla como anexo. |
| 06 Descomposición funcional | Se agregó "Fuente: Elaboración propia" al diagrama y se ajustó el formato. |
| 07 Búsqueda externa | Se cambiaron todas las claves. Se quitaron las 2 patentes falsas (US 6 283 682 y US 7 417 202) de las citas. En la tabla de *benchmarking*, el rango de Sir Meccanica Ws pasa a Ø 22–1700 mm (dato oficial) y se aclara que la C40 evolucionó en la serie LBM. La imagen de la patente US 7 020 942 ahora es una figura numerada. Se definieron las unidades de la ecuación de rpm. Las tablas usan `\toprule`/`\bottomrule`. |
| 08 Búsqueda interna | Se agregó el objetivo a "Sujeción de herramienta" (era la única subfunción sin él). Las figuras de las alternativas tienen título y fuente. La frase inicial ahora remite a la exploración sistemática, que es donde se hacen los descartes. |
| 09 Exploración sistemática | Se quitó un `\centering` suelto que centraba el resto del texto. Las figuras de los árboles tienen título. Se agregó una frase que conecta la tabla de combinación con el filtrado. |
| 10 Filtrado | Se corrigió el error `\textitBrida` (rompía la compilación). Los modelos se llamaban "Modelo 1–4" en el texto y "A–D" en las tablas; se unificó en A–D. En la matriz se quitaron los corchetes `[ ]`, se completó la suma de ceros de D (5) y se corrigió "presición". La tabla tenía 8 columnas declaradas para 5. Se justificó por qué D es la referencia y por qué cada modelo continúa, se descarta o se combina. Se corrigió "Ss recombinaran". |
| 11 Evaluación | El texto decía que la precisión y la durabilidad pesaban más que la portabilidad, pero la tabla da 35 % a la portabilidad. **Se ajustó el texto a la tabla** y se justificó con la encuesta (83,3 % prefiere un equipo portátil). Se quitaron los corchetes de los pesos, se usa coma decimal y la selección final se explica con los puntajes ponderados. |
| 12–14 CAD, FEA, planos | No existían en P1. Quedan con su título y la nota `% PENDIENTE`. |
| 15 Conclusiones | Decía "7 operadores", pero la encuesta tiene 6. Se corrigió. Se agregaron los apartados de recomendaciones y las conclusiones pendientes de los objetivos 3 a 5. |

## Lo que tienen que revisar ustedes

1. **Foto de la retroexcavadora (02):** su fuente era MaqBol, que no existe. ¿De dónde salió la foto? Si es suya, pongan "Fuente: Elaboración propia".
2. **Voltaje en la encuesta (05):** la tabla de necesidades dice que 7 de 8 técnicos usan 220 V (87,5 %), pero la de especificaciones dice 6 de 8. Confirmen el dato real.
3. **Portabilidad del Modelo AD (11):** el AD se fija con soldadura y aun así recibe 3 de 5 en portabilidad, frente a 5 del Modelo B. El docente podría cuestionarlo, porque la portabilidad es el criterio de mayor peso. Conviene justificarlo o revisar la fijación en el diseño CAD.
4. **Rango de Maucotools (07):** Ø 45–600 mm no aparece en su web. Confírmenlo con su catálogo.
5. **Resumen (00):** es un borrador; revísenlo.
6. **Compilación:** se probó con pdflatex y bibtex sin errores y con todas las citas resueltas (44 referencias). Hace falta una distribución de LaTeX con el paquete de idioma español y `IEEEtran.bst` (vienen en Overleaf, MiKTeX y TeX Live completo).

## Pulido sección por sección (desde el 26-10-2026)

Criterios acordados con Yeison: registro técnico-formal (ni coloquial ni rebuscado); nombrar el mecanismo concreto (desgaste, ovalización, pérdida de geometría) en vez de "falla", "daño" o "dependencia"; la introducción sigue la estructura de embudo (de lo general a lo particular).

### 01 Introducción (aplicada el 26-10-2026, queda como borrador)
- Estructura de embudo: mundo → Bolivia → Santa Cruz → alojamiento del pasador → propuesta.
- Se corrigió el papel del método de cinco pasos: genera conceptos; la selección se hace con las matrices de filtrado y evaluación (diapositivas 4 y 5).
- Se definió el alcance: CAD paramétrico de piezas y ensamble, FEA, planos; el prototipo físico no forma parte del trabajo.
- Se cita la bibliografía oficial del curso: Ulrich y Eppinger, 5.ª ed. en español (2013), y Liou (2008), en lugar de Ulrich 7.ª ed.
- Se quitó lo que repetía los Antecedentes, se moderó la promesa de resultados y se agregó el párrafo de organización del documento.
- Se revisará al terminar CAD, FEA y planos.
- Corrección del alcance (26-10-2026): se incluye el prototipo impreso en 3D de un módulo, para alinearlo con el objetivo específico 5 y el cronograma (entrega del 20/11).

### 02 Antecedentes (aplicada el 26-10-2026)
- Se reorganizó en cinco subsecciones, de lo general a lo particular: desgaste en la maquinaria pesada → parque de maquinaria en Bolivia y Santa Cruz → ovalización de alojamientos → reparación por recargue y mandrinado → limitaciones del recargue manual.
- Fuentes nuevas, verificadas en línea el 26-10-2026: Holmberg et al. 2017 (pérdidas por desgaste en minería), International Trade Administration 2026 (producción nacional nula e importaciones 2022–2024, datos del INE), Ministerio de Desarrollo Productivo/SIIP 2021 (Santa Cruz = 55 % de las importaciones de maquinaria agrícola) y Maucotools 2026 (mecanismo de ovalización y reparación in situ).
- Figuras nuevas: gráfico de importaciones 2022–2024 hecho en LaTeX (pgfplots, se agregó al preámbulo) y Fig. 1 de la patente US 6 295 707 B1 como ejemplo de equipo portátil internacional.
- Se quitó la foto de la retroexcavadora (su fuente, MaqBol, está fuera de línea).
- Se agregaron los datos de la encuesta (paradas > 24 h), la ecuación numerada del aporte térmico (HI = ηVI/v) y referencias a cada figura en el texto.
- La AWS D14 pasa de "regula la reparación" a "referencia de calidad" (queda % POR CONFIRMAR). La Ley 1391 se usa como evidencia de la importación. Se corrigió "distorsión de la ZAC".
- Prueba de compilación (copia en inglés/ieeetr): sin errores ni citas sin resolver.

## Repositorio y fuentes (26-10-2026)

- El informe se subió a GitHub: https://github.com/alba-k/portable-line-boring-welding (`.gitignore` deja fuera los auxiliares de LaTeX y `Mandriladora.pdf`).
- La carpeta `fuentes-verificadas/` pasó a llamarse `fuentes-utilizadas/`. Reúne los PDF de las fuentes citadas y un `README.md` con las 50 fuentes del informe: PDF guardados, PDF libres por descargar (con el nombre de archivo a usar), páginas web y videos, y libros/normas sin PDF (solo enlace). Se agregaron los PDF de Ulrich 5.ª ed. y Liou, y las diapositivas 4 y 5 del curso en `material-del-curso/`.
- Se agregó el PDF de la patente US 7 020 942 B2. Las notas de verificación quedaron en `fuentes-utilizadas/notas-de-verificacion/`.

## Ponerse al día con el cronograma (26-10-2026, aplicado con el visto bueno general de Yeison)

Base técnica nueva (carpetas aparte, no forman parte del PDF): `diseno-detalle/` (BOM, especificación por módulos, casos de carga y script de cálculo) y `planificacion/` (plan de recuperación y lista de pendientes).

### Decisiones de diseño tomadas por Claude (Yeison las dejó a su criterio)
- **Módulos B y D:** B = barra de mandrinar + collar con brida rígida (centrador Ø50 h7, 4 pernos M6) + bloque portacuchilla; D = carro de avance axial con husillo. *Por qué:* la "brida rígida con pernos axiales" del concepto AD es la sujeción de herramienta, así que pertenece al conjunto barra-herramienta; el avance es una función distinta y se separa.
- **Dos configuraciones de motor en el módulo C** (AC 0,75 kW + reductor para mandrinar; paso a paso NEMA 23 + planetario 1:20 para recargar). *Por qué:* el recargue gira a 0,3–3,2 rpm y el mandrinado a 10–190 rpm (relación ≈100:1) y el variador no cubre ese rango; el paso a paso solo se descartó en P1 por par de corte, que en el recargue no existe. CLIMAX resuelve lo mismo con su unidad BW3000.
- **Paso de gas y corriente a la antorcha:** colector rotativo (como en los equipos CLIMAX de recargue). Respaldo para el prototipo: giro limitado ±1,5 vueltas.
- **Fijación por soldadura:** se sueldan patines sacrificables A36 y los soportes se atornillan a ellos. Justifica la portabilidad del Modelo AD.

### Por sección
| Sección | Cambios |
|---|---|
| 00 Resumen | Reescrito con el alcance completo (CAD, FEA, prototipo impreso) y la nueva puntuación 4,15. Quedan cifras `[XX]` a completar. |
| 03 Problemática | Párrafo inicial con datos de importación (ITA 2026, SIIP 2021), cita de Kou junto a Lancaster, dato de paradas > 24 h de la encuesta y enunciado explícito del problema. Se quitó "barreno" por "alojamiento". |
| 04 Objetivos | Objetivos 3–5 con criterios medibles: configuraciones y masa (3), FS ≥ 2 y contraste con el cálculo analítico (4), impresión 3D y sincronización rotación-avance (5). |
| 05 Necesidades | Especificación de masa dividida en "máquina montada ≤ 35 kg (configuración de referencia)" y "módulo más pesado ≤ 15 kg". Se agregaron las velocidades de giro de mandrinado y de recargue. |
| 07 Búsqueda externa | Nueva subsección "Implicaciones para el diseño": rotación y avance independientes, dos regímenes de velocidad, soportes autoalineables y colector rotativo, cada una con su fuente. |
| 08 Búsqueda interna | Las 6 imágenes sueltas de S1 se unieron en una figura numerada con subfiguras y título. |
| 09 Exploración (P1: 5/10) | Gráfico de la tabla de combinación general (`tabla-combinacion-general.png`), conteo de 108 combinaciones y subsección con las 3 reglas de selección de conceptos (corrige "Conceptos", P1: 3/10). |
| 10 Filtrado (P1: 7/10) | Definición de cada criterio y vínculo con las necesidades. |
| 11 Evaluación (P1: 5/10) | Pesos derivados de las necesidades (tabla necesidad → evidencia → importancia → peso): precisión 25, portabilidad 25, manejo 20, durabilidad 15, manufactura 15. Resultado AD 4,15 frente a B 3,70. Justificación de calificaciones y análisis de sensibilidad. Cierra el punto 3 de "Lo que tienen que revisar". |
| 12 Diseño CAD | Borrador completo: módulos, piezas, materiales, configuraciones, ensamble y masa. Las figuras son recuadros "Figura pendiente" hasta tener las capturas. |
| 13 FEA | Borrador: casos de carga, verificación analítica de la barra, estudios 1 (placa portarrodamiento, pieza crítica) y 2 (barra, pieza representativa) con sujeciones, cargas y malla; tabla de validación con `[XX]`. Referencias nuevas: Kalpakjian y Schmid 2014, Budynas y Nisbett 2019. |
| 14 Planos | Borrador: normas ISO (5457, 7200, 128-1, 129-1, 286-1, 1101, 21920-1), contenido del carimbo y lista de 13 planos. |
| 15 Conclusiones | Conclusión 2 actualizada (4,15 / 3,70). Borradores de las conclusiones 3, 4 y 5 con `[XX]` y 5 recomendaciones técnicas. |

Compilación de prueba (copia en inglés/ieeetr en la VM): 53 páginas, sin errores ni referencias sin resolver.

## Búsqueda interna rehecha con prompts de imagen (26-10-2026, a pedido de Yeison)

- **Problema:** las figuras de las alternativas (`solucion-s1-1` … `solucion-s5`) eran imágenes generadas sin control: texto ilegible o inventado, numeración equivocada (S4.x en la figura de S3) y piezas que no corresponden a la aplicación.
- **Cambio:** cada una de las 30 alternativas tiene ahora un párrafo técnico (principio de funcionamiento, cómo cumple el objetivo de la subfunción y sus limitaciones, coherentes con los descartes de la Sección 09) y su propia figura con leyenda numerada. Se agregó un párrafo de método al inicio y uno de contexto por subfunción (rangos de la Tabla de especificaciones).
- **Figuras:** mientras no exista la imagen, el informe muestra un recuadro con el prompt para Gemini. Al guardar la imagen como `08-busqueda-interna/recursos/alt-sN-M.png` y recompilar, se inserta sola y el pie cambia a "ilustración generada con IA (Google Gemini)". Los prompts piden croquis técnico, fondo blanco, un color de acento y **ningún texto** (solo números en círculos); la leyenda de cada número va en el pie de figura, así se evita el texto deformado.
- **Archivos:** `propuestas/08/PROMPTS-GEMINI.md` (los 30 prompts para copiar y pegar) y `propuestas/08/generar_08.py` (genera la sección y los prompts desde una sola fuente). Las imágenes `solucion-*.jpeg` ya no se usan; se pueden borrar.
- Ajustes de redacción: "Operario llevando el alambre a mano" pasa a "Alimentación manual del alambre por un operario auxiliar". Se nombran mecanismos concretos (soplo magnético, curado, entrehierro, perturbaciones de la alta frecuencia TIG).
- Compilación de prueba: 61 páginas (antes 53), sin errores. La sección 08 ocupa unas 15 páginas mientras tenga los recuadros; con imágenes a 0,62 del ancho queda en un tamaño similar.

## Revisión completa y búsqueda externa reforzada (26-10-2026, a pedido de Yeison)

- **Sección 08 en el PC:** la versión nueva (30 alternativas con prompts) estaba en `propuestas/08/`, pero en `08-busqueda-interna/` había quedado la versión anterior. Se copió la nueva; el informe pasa de 61 a 62 páginas.
- **07 Búsqueda externa (versión 2):** reorganizada en secuencia de reparación de referencia, patentes, equipos comerciales, trabajos académicos, recomendaciones de técnicos, normas por subfunción, parámetros técnicos e implicaciones para el diseño. Fuentes nuevas verificadas en línea el 26-10-2026:
  - Patente US 4 932 814 (York, 1990): rotación y avance con motores separados y collares soldados temporalmente; es el antecedente más cercano al concepto AD.
  - CLIMAX BB3000 (hoja técnica): Ø38,1–127 mm, barra Ø31,8 mm, 0,74 kW, 52–185 rpm, rótulas con 5° de desalineación, montaje en unos 27 min, unidad motriz de 15,9 kg.
  - CLIMAX BW3000 corregido con su página: paso 1,0–5,6 mm, carrera 152,4/304,8 mm, alambre 0,58–1,14 mm.
  - York 4-14ET y York 830 Smart Weld (MIG); Sir Meccanica WS1 Plus (barra Ø35, kit Ø20, 20 kg); Maucotools LBM250 (reemplaza el rango Ø45–600 mm, que no se pudo verificar).
  - Trabajos académicos: Torims et al. 2011 (dos artículos, renovación in situ de alojamientos del cucharón), Frozza 2023 (UTFPR), Ríos et al. 2013 (Pascual Bravo), Fonseca y Salazar 2016 (USTA), Hernández Chinea 2015 (ULL); se retoman Marusich 2022, Camputiz 2008 y Saenz 2024 de la Introducción.
  - Foro HeavyEquipmentForums ("Why do some line bore repairs not last?"), citado como experiencia de campo no revisada por pares.
  - AWS Welding Digest 2024: D14.0:2024 reúne y reemplaza a D14.1, D14.3 y D14.4.
- La Tabla de *benchmarking* ahora compara 7 equipos con el diseño propuesto. Se quitaron la tabla de síntesis de normas (repetía la lista de normas) y la segunda ecuación del aporte térmico (ahora remite a la Ecuación de los Antecedentes). Se reemplazó "barreno" por "alojamiento".
- **05 Necesidades:** porcentajes con coma decimal (83,3; 66,7; 75,0; 87,5; 62,5); "Velocidad de avance lineal paramétrica" pasa a "Paso de avance en recargue", con respaldo en el BW3000; el origen de la velocidad de giro remite a la Ecuación de la Sección 07.
- **03 Problemática y 11 Evaluación:** se quitó "de alto costo" (no hay cifra que lo respalde) y las referencias a la Sección 7 ahora son automáticas.
- **15 Conclusiones:** la conclusión 1 menciona York, las patentes y los trabajos académicos.
- Compilación de prueba (copia en inglés/ieeetr): 62 páginas, sin errores ni citas sin resolver.
- Hallazgos que requieren decisión: `planificacion/PENDIENTES-Y-MEJORAS.md`, sección 5.

## Historial de versiones del PDF

Cada versión compilada se guarda en `versiones/` como `Mandriladora_vNN_AAAA-MM-DD.pdf`. Para generar una nueva, doble clic en `compilar-y-guardar-version.bat` (usa el MiKTeX de tu PC).

| Versión | Fecha | Cambios |
|---|---|---|
| v01 | 25-10-2026 | Informe P1 migrado al esqueleto nuevo (estado inicial antes del pulido). |

## Reorganización de carpetas (01-11-2026)

Estructura nueva: `00-notas/`, `1-paper/`, `2-solidworks/`, `3-planificacion/` y `4-clases-referencias/`. La tabla de equivalencias de rutas está en `HISTORIAL-CAMBIOS.md` ("Reorganización de carpetas"). Las rutas de este registro anteriores a esta fecha son las viejas.


## Problemática puntual (02-11-2026, a pedido de Yeison)

- **03 Problemática:** los 3 párrafos se reemplazaron por uno solo de 3 oraciones (situación → efecto → consecuencia), basado en la versión de la 1.ª presentación. Citas: Lancaster 1986 (variación del avance y del arco en soldadura manual) y Kou 2020 (aporte térmico irregular → espesor no uniforme y defectos de fusión). Se quitaron la palabra "falta", el dato de paradas > 24 h, la importación (ya está en Antecedentes) y la mención a equipos extranjeros. Pregunta de investigación y beneficiarios sin cambios.
- Original guardado en `_to_delete/originales-02-11/problema_antes.txt`.
- **02 Antecedentes:** el título "Limitaciones del recargue manual" pasa a "Aporte térmico en el recargue manual". **03:** la última oración ahora dice que el mandrinado debe remover el exceso de material en las zonas de mayor espesor y que la calidad de la reparación varía de un alojamiento a otro. Original de 02 en `_to_delete/originales-02-11/`.
- **03:** se quitó la "Pregunta de investigación" (las rúbricas P1 y P2 no la piden y repetía el objetivo general).
- **04 Objetivos (02-11-2026):** reescritos con la estructura qué + cómo + para qué (P1: 8/10, "no completamente definidos"). General: CAD + CAE, controla rotación y avance, recargue uniforme para el mandrinado final; se quitaron "simulación cinemática", "corregir" y "prolongar la vida útil". Específicos: 5, uno por entregable (requerimientos, concepto, CAD con masas 35/15 kg, FEA en régimen elástico, planos ISO). Se quitaron el FS = 2 (sin respaldo en la Tabla de especificaciones) y el de impresión 3D (pendiente de decidir). Original en `_to_delete/originales-02-11/objetivos_antes.txt`.
- **04 Objetivos específicos (02-11-2026, v2):** 6 objetivos por etapa (contextualización, diseño conceptual, diseño de detalle, análisis estructural, prototipado, documentación), con valores de la Tabla de especificaciones y de `CASOS-DE-CARGA.md` (Ø30–150 mm, 100–600 mm, 35/15 kg, FS ≥ 2, IT7, 1–5 mm/rev). El 3 nombra lo que revisa la rúbrica P2 (configuraciones, materiales, ensamble realizando la actividad). **Pendiente:** decidir si el 5 (prototipo impreso) se cumple antes del 20/11 o pasa a la etapa final; la rúbrica P2 no lo evalúa y las conclusiones deben responder a todos los objetivos.

## Sección 05 compactada con los datos de la encuesta (02-11-2026, a pedido de Mauri)

- **Datos:** CSV de Google Forms (15 respuestas: 8 técnicos y 7 operadores; un operador no respondió la sección de operación, que queda con n = 6). Copia en `05-necesidades-especificaciones/recursos/encuesta-respuestas.csv`.
- **Incongruencias resueltas:** los gráficos viejos de operadores decían "de 7" porque incluían a un técnico que respondió esa sección; ahora solo cuentan los 6 operadores (coincide con la Tabla 1 y con los pesos de la Sección 11). Suministro eléctrico: la Tabla 2 decía 6/8; el dato real es 5/8 red monofásica + 2/8 generador + 1/8 trifásica.
- **Figuras:** de 4 figuras (12 gráficos) a 2, generadas desde el CSV con `recursos/fig_encuesta.py` (tipografía Latin Modern; en oscuro, las respuestas que cubre la especificación). Las 4 figuras viejas están en `_to_delete/figuras-encuesta-antiguas/`.
- **Tabla 1:** necesidades N1–N9 redactadas al estilo de Ulrich y Eppinger ("El equipo…"), con la respuesta de la encuesta y la frecuencia.
- **Tabla 2:** columna "Nec." que liga cada métrica a su necesidad; filas nuevas de factor de seguridad ≥ 2 y flecha ≤ IT7 (35 µm en Ø100, ISO 286-1), que respaldan el objetivo 4.
- **Estilo de tablas:** preámbulo con `\usepackage[table]{xcolor}` y el comando `\estilotabla` (encabezado gris y filas alternadas), aplicado por ahora solo a las tablas de la Sección 05.
- Redacción sin "inactividad crítica", "paradas inaceptables", "estadísticamente" ni "prototipo funcional". La sección pasa de ~4 a ~2,5 páginas; el informe, de 63 a 62.
- Otros: 02 Antecedentes ahora remite a la Tabla de necesidades (la figura de paradas ya no existe); 11 Evaluación: 66,6 % → 66,7 %.
- Originales en `_to_delete/originales-02-11/`.
- **04 Objetivos (02-11-2026):** se quitaron las etiquetas en negrita (Contextualización, Diseño conceptual, etc.); cada objetivo empieza directamente con su verbo. El 6 (planos) queda pendiente de consulta con el docente.
- **05 (02-11-2026, revisión de Mauri):** gráficos de la encuesta rehechos en pgfplots con el mismo estilo que la figura de importaciones (gris oscuro = respuestas que sustentan la necesidad o la especificación; gris claro = el resto); técnicos en cuadrícula 2 × 2. Se quitó N9 (tiempo de reparación del desgaste severo: es un dato del problema, no una necesidad). Encabezados: "Frecuencia" → "Encuestados", "Nec." → "Necesidad"; la Tabla 2 muestra también el % de la encuesta. Citas nuevas en `05-necesidades-especificaciones/referencias.bib`: ISO 11228-1:2021 (masa de referencia para manipulación por una persona → módulo ≤ 15 kg) y Mott et al. 2018 (N = 2,0–2,5 para elementos de máquina con cargas dinámicas → FS ≥ 2). El tiempo de acople < 30 min se respalda con el CLIMAX BB3000 (unos 27 min). Las imágenes PNG de `fig_encuesta.py` quedan como respaldo; el informe ya no las usa.
- **Pendiente:** confirmar el proceso de soldadura del Modelo AD (la encuesta da GTAW 5/8, pero el recargue automático con giro suele usar alambre continuo GMAW, como CLIMAX BW3000 y York).
- **05 (02-11-2026):** se aclaró que el sistema no incluye fuente de soldadura (se acopla a la antorcha del equipo existente). Tabla 2: fila nueva "Interfaz con el equipo de soldadura" (N8) y proceso cambiado a "GMAW (GTAW opcional)", con el criterio de alambre continuo de CLIMAX BW3000 y York. **Pendiente para la Sección 12:** cambiar la antorcha TIG WP-17 del módulo E por una antorcha MIG (decisión de `1-paper/00-notas/sugerencias/01`, opción A).
- **05 (02-11-2026):** alimentación solo 220 V monofásica (7/8 con red o generador); interfaz = porta-antorcha para antorcha comercial (se diseña solo el acople); proceso = alambre continuo (GMAW).

## Sección 06 con los diagramas de la propuesta (02-11-2026, criterio delegado por Mauri)

- Se aplicó la propuesta de `1-paper/00-notas/propuestas/06/` (sugerencia 02) con ajustes: fuente **MIG** (antes TIG), proceso P **GMAW con alambre continuo** (antes GTAW), "Conducir alambre, gas y corriente a la antorcha"; se quitó la tabla de flujos (repetía la caja negra) y la referencia a la figura de la encuesta que ya no existe; el texto de S1–S5 quedó en una línea cada uno; S3 menciona el acople de la antorcha del taller.
- Las 5 subfunciones conservan el nombre usado en las secciones 08 y 09 (S1–S5), así que esas secciones no cambian.
- Preámbulo: `\usetikzlibrary{babel,arrows.meta}`. El diagrama de subfunciones flota arriba de página (`[!t]`) para no dejar media hoja en blanco; el informe queda en 62 páginas.
- Figuras PNG antiguas en `_to_delete/figuras-seccion06-antiguas/`; texto original en `_to_delete/originales-02-11/`.
- **07 (02-11-2026):** fecha de consulta general ("entre finales de agosto e inicios de noviembre de 2026"); la oración de la pasada de acabado ahora cita la Tabla de casos de carga (C3) y la fuente de la recomendación de 0,25 mm (foro HEF).
- **08 (02-11-2026):** ilustraciones nuevas S1.1, S1.3–S1.6; S1.2 se mantiene.
- **08 (02-11-2026):** S1.2 reemplazada por una versión nueva con la barra coaxial con el agujero.
- **08 (02-11-2026):** S1.6 reemplazada (mandril coaxial en la placa, una sola manguera); pie de figura sin "en corte".
- **08 (02-11-2026):** S2.1 nueva (generada en Gemini a partir del esquema de referencia `propuestas/08/referencias-s2/ref-s2-1.png`).
- **08/09/10 (02-11-2026):** S2.2 pasa de "motorreductor trifásico" a "motorreductor monofásico" (220 V directo a la red; limitación: velocidad casi fija, no admite variador convencional). Pie y prompt de la figura actualizados (caja de mando con interruptor en lugar de variador). **Pendiente de revisar:** la Sección 12 usa un motor trifásico de 0,75 kW con variador de entrada monofásica (sigue cumpliendo 220 V monofásico).
- **08 (02-11-2026):** S2.2 nueva (motorreductor monofásico, a partir de `ref-s2-2.png`).
- **08 (02-11-2026):** S2.2 reemplazada (eje de salida centrado que entra al acople); pie: (3) acople entre el eje de salida y la barra.
- **08 (02-11-2026):** S2.2 reemplazada por la versión con el eje de salida centrado entrando al acople; pie: (3) acople entre el eje de salida y la barra. Versión anterior en `_to_delete/ilustraciones-08-antiguas/alt-s2-2_v1.png`.
- **08 (02-11-2026):** S2.3 nueva (motor paso a paso acostado en la punta del sin fin, sin fin bajo la corona). Detalle aceptado: la barra no se ve llegar al centro de la corona.
- **08 (02-11-2026):** S2.4 nueva (bicicleta estática; barra por el agujero, piñón en la barra, plato y piñón coplanares).
- **08 (02-11-2026):** S2.5 nueva (servomotor + reductor planetario coaxiales con la barra).
- **08 (02-11-2026):** S2.6 nueva (motor AC paralelo bajo la barra con correa dentada). S2 completa: 6/6 ilustraciones.
- **08 (02-11-2026):** S2.6 reemplazada (correa cerrando ambas poleas; punta de la barra en el cubo). Anterior en `_to_delete/ilustraciones-08-antiguas/alt-s2-6_v1.png`.
- **08 (03-11-2026):** S3.1 nueva (acoplamiento elástico de garras).
- **08 (03-11-2026):** S3.2 nueva (bloque con ranura transversal).
- **08 (03-11-2026):** S3.3 nueva (portabrocas de tres mordazas).
- **08 (03-11-2026):** S3.4 nueva (cabezal con chavetas, vista despiezada).
- **08 (03-11-2026):** S3.5 nueva (brida rígida con centrador y pernos; portaantorcha alternativo).
- **08 (03-11-2026):** S3.6 nueva (portapinzas hidráulico). S3 completa: 6/6.
