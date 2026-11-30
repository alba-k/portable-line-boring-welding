# Propuesta de reestructura del proyecto (solo propuesta, nada movido)

*28-11-2026. Basada en la carpeta real de la laptop de Json. Pendiente de aprobación.*

## 0. Lo que se vio en la carpeta real

- **La causa principal de las rutas largas es la raíz, no la jerarquía.** La ruta base `D:\5th-semester\[IMT-211] CAD, CAE Y PROTOTIPADO (ASTURIZAGA HURTADO DE MENDOZA DANIEL RAUL)\Project\Mandriladora\` ya gasta **126 caracteres**. De 719 archivos de `2-solidworks`, **149 pasan de 250 caracteres** de ruta completa y 666 pasan de 200 (límite práctico de SolidWorks: 260). El peor caso es `...\01 Estudio 3D\211203-15-1005-R01--CuerpoUnidadDeGiro\planos\_anteriores\*.png` (unos 290).
- Hay doble nivel `2-solidworks\211203-Mandriladora\` (renombrado ya desde `2112nn-`), más `03 Diseno 3D\01 Estudio 3D\<pieza>\planos\_anteriores`.
- **No existe ningún `.SLDDRW` propio** en el árbol (solo los de proveedores dentro de `_origen`). Los planos vigentes son PDF; Json y Julio los rehacen.
- `2112nn Variables globales.txt` ya está en `00 Obsoletos` del CAD. Hoy las variables viven en `*--Variables.txt` por pieza y `VariablesMaestro/Partes` (30-1008) con `ActualizarVariables.ps1`. Si alguna pieza aún tiene vinculado el archivo viejo se ve en SolidWorks: *Herramientas, Ecuaciones, Vincular a archivo externo*. Si no está vinculado, se queda en obsoletos y no se elimina (regla de Json).
- **`1-paper/borrador-marco-teorico` NO es obsoleto**: el `.tex` final lo usa (`\graphicspath`, `\input{borrador-marco-teorico/marco-teorico/marco-teorico_final.txt}` y la bibliografía `referencias.bib`). Moverlo rompe la compilación. Lo único candidato a obsoleto ahí son los `.tex` de prueba (`prueba-marco-teorico.tex`, `marco-teorico-FEA-CAD.tex`), **después de confirmar** que el final no los incluye. Renombrar la carpeta a `marco-teorico` exige editar el `.tex` (hay que pedir permiso).
- Los estudios de `01 Estudio 3D` no son todos obsoletos: la carpeta `...1005-R01--CuerpoUnidadDeGiro` contiene los generadores vigentes (`carcasa_giro.py`, `verificar.py`) y la `1022` y la `1027` (carro) son de hoy. Lo obsoleto son los `_anteriores`, `R02` y los `.stl` temporales.

## 1. Árbol propuesto

Mayúsculas solo en las carpetas principales y de estado. La raíz corta es la medida más efectiva (de 126 a unos 15 caracteres).

```
C:\CAD\MANDRI\                      <- raíz corta (clon del repo git). Julio usa la misma ruta.
├─ 00-NOTAS\                        <- 00-notas + 2-solidworks\00-notas (BOM, CODIFICACION, DATOS, ESPEC.)
│  └─ OBSOLETOS\2026-11-28_<descripcion>\
├─ 01-INFORME\                      <- 1-paper (fase 2, ver nota del .tex)
│  ├─ MARCO-TEORICO\                <- hoy borrador-marco-teorico (usado por el .tex final)
│  ├─ VERSIONES\                    <- PDF v01..v11
│  └─ OBSOLETOS\
├─ 02-CAD\                          <- 2-solidworks\211203-Mandriladora
│  ├─ 01-PIEZAS\                    <- 03 Diseno 3D (15 = piezas, 30 = ensambles, juntos)
│  ├─ 02-COMPONENTES\               <- 04 Componentes (comprados / Toolbox)
│  │  └─ 01-MOTORES  02-RODAMIENTOS  03-TRANSMISION  04-TORNILLERIA  05-CORTE  06-SOLDADURA  07-ELECTRICO  08-RETENES
│  ├─ 03-ESTUDIOS\                  <- 01 Estudio 3D (generadores .py y piezas sin codigo)
│  ├─ 04-VARIABLES\                 <- *--Variables.txt, VariablesMaestro/Partes, ActualizarVariables
│  ├─ 05-IMPLANTACION\
│  └─ OBSOLETOS\2026-11-28_<descripcion>\
├─ 03-ANALISIS\                     <- ANALISIS: FEA y simulaciones (analisis-fea + analisis cae)
│  ├─ FEA\  (casos, resultados .md/.csv; los .CWR >100 MB quedan fuera de git)
│  └─ OBSOLETOS\
├─ 04-PLANOS\
│  ├─ PLANTILLAS\                   <- Plano-UCB-A3/A4-Carimbo.DRWDOT (no se tocan)
│  ├─ SLDDRW\                       <- planos nativos (los vigentes, el original)
│  ├─ PDF\                          <- exportes de fabricación y montaje
│  ├─ CLIENTE\                      <- planos de cliente (20) y de layout (21)
│  └─ OBSOLETOS\
├─ 05-REFERENCIAS\                  <- 4-clases-referencias + 5-seleccion-componentes
├─ 06-PLANIFICACION\                <- cronograma, rúbrica
└─ README.md  GUIA-JULIO.md  .gitignore
```

Cada carpeta que hoy tiene `00 Obsoletos` pasa a `OBSOLETOS` (mayúsculas), con subcarpetas `AAAA-MM-DD_<descripcion>`. `FEA` dentro de `03-ANALISIS` evita saturar la raíz y los resultados pesados se excluyen en `.gitignore`.

Longitud resultante: `C:\CAD\MANDRI\02-CAD\01-PIEZAS\` son 31 caracteres frente a los 160 de hoy; el peor archivo actual (unos 290) bajaría a menos de 160.

## 2. Guía de nomenclatura y revisiones

1. **Archivo:** `211203-TT-CCCC-Rnn--Nombre.ext`. TT = 15 pieza, 30 ensamble, 20 cliente, 21 layout. `Nombre` en CamelCase, **sin tildes ni espacios y de máximo 25 caracteres**.
2. **Carpetas:** máximo 20 caracteres, sin espacios. Principales y de estado en MAYÚSCULAS (`OBSOLETOS`, `PLANOS`, `ANALISIS`, `NOTAS`); el resto con prefijo numérico de dos dígitos.
3. **Plano nativo y PDF con el mismo nombre que la pieza:** `211203-15-1010-R00--Plano.SLDDRW` y `211203-15-1010-R00--Plano.pdf`. Plano de cliente: `211203-20-1000-R00--Cliente.pdf` (el 21 para layout). Así se distinguen por la carpeta y por el sufijo.
4. **Revisiones:** al pasar a R01 se copia la R00 a `OBSOLETOS\AAAA-MM-DD_R00-<pieza>` antes de renombrar. En la carpeta de trabajo solo queda la revisión vigente, más la anterior si todavía la usa un ensamble.
5. **Obsoletos:** nada se borra; cada movimiento queda en `HISTORIAL-CAMBIOS.md` con fecha y motivo.
6. **Componentes comprados:** `Tipo-Norma-Medida--Toolbox` (ej. `Tornillo-ISO4762-M5x16--Toolbox`); sin código de plano.

## 3. Plan de acción (sin romper referencias)

Regla de oro: **SolidWorks cerrado y copia de seguridad** (`_respaldo_AAAA-MM-DD` fuera del repo) antes de cada fase. Nunca mover o renombrar piezas con el Explorador de Windows.

**Fase 1: raíz corta (riesgo bajo, mayor ganancia).**
1. Cerrar SolidWorks; hacer commit o respaldo del estado actual.
2. Copiar (no mover) la carpeta `Mandriladora` completa a `C:\CAD\MANDRI` conservando la estructura interna.
3. Abrir `30-1000` desde la nueva ruta; si SolidWorks pregunta por referencias, usar *Archivo, Buscar referencias* y confirmar que todas resuelven. Compilar el informe desde la nueva ruta.
4. Cuando todo abra bien, la carpeta vieja pasa a `_respaldo` (no se borra).

**Fase 2: aplanar y renombrar carpetas internas (riesgo medio).**
1. Con SolidWorks abierto: abrir el ensamble raíz (`30-1000`, `30-1009`, `30-1012`).
2. Para cada documento a mover, usar *Guardar como* **dentro del ensamble** con la ruta nueva; esto actualiza la referencia (método que ya usamos hoy con las piezas de Julio). Alternativa: *Pack and Go* con carpeta destino nueva.
3. Verificar con *Buscar referencias* que ninguna apunta a la ruta vieja y guardar el ensamble.
4. Mover lo viejo a `OBSOLETOS\AAAA-MM-DD_<descripcion>` (con SolidWorks cerrado).
5. Actualizar rutas en `ActualizarVariables.ps1`, `compilar-y-guardar-version.bat`, `GUIA-JULIO.md`, `README.md` y `CODIFICACION-Y-CARPETAS.md`.

**Fase 3: informe (requiere permiso para editar el `.tex`).** Renombrar `borrador-marco-teorico` a `MARCO-TEORICO` y actualizar las 3 rutas del `.tex`; compilar y confirmar 0 errores.

**Orden recomendado:** primero la Fase 1 (resuelve casi todo), luego la limpieza a obsoletos que ya está lista, y recién después la Fase 2 si aún se necesita.

## 4. Pendientes de decisión de Json

- ¿Raíz `C:\CAD\MANDRI` (Julio debe usar la misma)?
- ¿Se aplica la Fase 2 completa o solo las carpetas de planos y análisis?
- ¿Se editan los 3 renombres en el `.tex` (Fase 3)?
- Confirmar en SolidWorks que ya no se usa el vínculo a `2112nn Variables globales.txt`.
