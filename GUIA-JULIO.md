# Guía para Julio: cómo está organizado el proyecto y cómo trabajar

*Escrita el 15-11-2026.* Resume cómo está el repositorio, cómo se nombran los archivos de SolidWorks y cómo se usan las variables. Si algo no coincide con lo que ves en tu carpeta, avisa a Mauri antes de cambiarlo.

---

## 0. Antes de empezar: versión de SolidWorks

**Todos los archivos `.SLDPRT` y `.SLDASM` están guardados en SolidWorks 2025.** SolidWorks no abre archivos de una versión más nueva: con SolidWorks 2024 no se pueden abrir. Intentamos pasarlos a 2024, pero SolidWorks 2025 no permite guardar en una versión anterior.

Qué hacer:

1. Instala **SolidWorks 2025** desde la página **Universo de Mecatrónica**, donde se indica esa versión.
2. Instala solo SolidWorks 2025. No hace falta desinstalar nada más ni instalar otros programas.
3. Cuando lo tengas, abre una pieza simple (por ejemplo la `211203-15-1004-R00--TapaPortarrodamiento.SLDPRT`) para comprobar que abre bien.

Mientras tanto puedes revisar los `.txt` de variables, las notas `.md` y el informe, que no dependen de la versión.

---

## 1. Bajar el proyecto con Git

El repositorio está en GitHub: `alba-k/portable-line-boring-welding` (rama `main`). Mauri tiene que darte acceso como colaborador.

La primera vez (en la carpeta donde quieras el proyecto):

```powershell
git clone https://github.com/alba-k/portable-line-boring-welding.git Mandriladora
cd Mandriladora
git config core.longpaths true
```

`core.longpaths` hace falta porque algunas rutas de SolidWorks son muy largas para Windows.

Cada vez que trabajes:

```powershell
git pull                      # 1. antes de empezar, traer lo último
# ... trabajas en SolidWorks o en el informe ...
git add -A
git commit -m "Qué cambié"    # 2. describe el cambio en una línea
git push                      # 3. al terminar
```

**Reglas para no pisarnos:**

- Avisa a Mauri qué pieza vas a abrir. Los archivos de SolidWorks son binarios: si los dos cambiamos la misma pieza, Git no puede juntar los cambios y uno se pierde.
- Cierra SolidWorks antes de hacer `git add`. Mientras una pieza está abierta, SolidWorks crea un archivo temporal `~$nombre.SLDPRT`; Git ya lo ignora, pero la pieza puede quedar a medio guardar.
- Si `git push` falla con *Failed to connect* o *Connection was reset*, repítelo: es la red.

### Qué NO está en Git

| Qué | Por qué |
|---|---|
| Carpetas `_to_delete/` | Son archivos sobrantes para revisar a mano. En este proyecto **no se borra nada**: lo que sobra se mueve a `_to_delete/`. |
| Temporales `~$*` | Los crean SolidWorks y Office al abrir un archivo. |
| `videoplayback.mp4` (video de la TDG50) | Pesa 173 MB y GitHub no acepta archivos de más de 100 MB. Pídeselo a Mauri si lo necesitas. Los fotogramas están en `Video_fotogramas/`. |
| `4-clases-referencias/material-del-curso/` | Material del docente (derechos de autor). |
| `1-paper/Mandriladora.pdf` | Se genera al compilar. Las versiones numeradas sí están, en `1-paper/versiones/`. |
| Respaldos comprimidos (`_respaldo_*`) | Copias de seguridad locales de Mauri. |

---

## 2. Estructura de carpetas del repositorio

| Carpeta | Qué hay |
|---|---|
| `README.md` | Estado del proyecto y estructura general. |
| `GUIA-JULIO.md` | Esta guía. |
| `00-notas/` | `CONTEXTO_1_Soldadura_IMT211.md` (contexto general), `HISTORIAL-CAMBIOS.md` (todo lo que se hizo, por fecha) y `MEJORAS.md` (cambios técnicos al informe). |
| `1-paper/` | El informe en LaTeX. `Mandriladora.tex` es el principal; cada sección tiene su carpeta (`00-resumen` … `15-conclusiones-recomendaciones`) con su `.txt`, su `referencias.bib` y `recursos/` con las figuras. Se compila con `compilar-y-guardar-version.bat`. |
| `2-solidworks/00-notas/` | `ESPECIFICACION-MODULOS.md` (módulos A–E y quién hace qué), `BOM.csv`, `CODIFICACION-Y-CARPETAS.md`, `DATOS-TECNICOS-Y-FUENTES.md` y `REFERENCIAS-PROTOTIPOS.md`. |
| `2-solidworks/2112nn-Mandriladora/` | **El proyecto CAD.** Ver la sección 4. |
| `2-solidworks/analisis-fea/` | Casos de carga (`CASOS-DE-CARGA.md`, `casos_de_carga.py`) y estudios FEA. |
| `3-planificacion/` | Plan, pendientes, cronograma y rúbricas (`rubrica/estado.csv`). |
| `4-clases-referencias/` | `INDICE.md` del material de la materia. |
| `5-seleccion-componentes/` | `SELECCION-COMPONENTES.md` y enlaces de descarga de los componentes comerciales. |

---

## 3. Codificación de planos y archivos

Según la clase del Ing. Asturizaga. El detalle completo está en `2-solidworks/00-notas/CODIFICACION-Y-CARPETAS.md`.

### 3.1 El código

```
211203-15-1004-R00
│   │  │  │ │   └── Revisión: R00, R01, R02…
│   │  │  │ └────── Contador del plano (01 a 99; 00 solo para el conjunto general)
│   │  │  └──────── Zona: siempre 10
│   │  └─────────── Tipo de plano
│   └────────────── 03 = código de nuestro proyecto (soldadura)
└────────────────── 211 = materia IMT-211, 2 = semestre 2
```

| Tipo | Qué es |
|---|---|
| `15` | Pieza de fabricación |
| `30` | Ensamble o conjunto |
| `31` | Implantación (la máquina en su entorno) |
| `20` | Plano de cliente |
| `21` | Plano de layout |

**Los componentes comprados o descargados (motores, rodamientos, tornillos, chavetas, retenes, acoples) no llevan código.** Se nombran por lo que son, por ejemplo `Rodamiento-32014-Timken-Cono.SLDPRT` o `Chaveta-DIN6885-B14x9x140.SLDPRT`.

### 3.2 Cómo se escribe el nombre del archivo

En los archivos que ya existen se usa este formato, sin espacios ni tildes:

```
<código>-<revisión>--<NombreEnCamelCase>.SLDPRT
211203-15-1004-R00--TapaPortarrodamiento.SLDPRT
```

Usa el mismo formato para las piezas nuevas, así el script de variables las encuentra (sección 5).

> Nota: la carpeta todavía se llama `2112nn-Mandriladora` (de cuando no teníamos el código 03). No la renombres: el script y los ensambles usan esa ruta.

### 3.3 Contadores ya usados

**Revisa esta tabla antes de usar un contador nuevo** y avisa cuál tomas, para no repetirlo.

| Código | Qué es | Estado en la carpeta |
|---|---|---|
| `211203-15-1001` | Barra portaherramientas (configuraciones Ø35 / Ø50) | Reservado, sin archivo |
| `211203-15-1002` | Eje hueco portacorona | `03 Diseno 3D` |
| `211203-15-1003` | Casquillo reductor | `03 Diseno 3D` |
| `211203-15-1004` | Tapa portarrodamiento | `03 Diseno 3D` |
| `211203-15-1005` | Cuerpo de la unidad de giro | Solo su `.txt` de variables; la pieza está por hacer |
| `211203-15-1006` | Casquillo separador | `03 Diseno 3D` |
| `211203-15-1007` | Portarrodamiento axial de empuje | Reservado, sin archivo |
| `211203-30-1008` | Ensamble de la unidad de giro | Solo el maestro de variables; el ensamble está por hacer |
| `211203-15-1009` | Corona | `04 Componentes/03 Transmision` |
| `211203-15-1010` | Tornillo sinfín | `04 Componentes/03 Transmision` |
| `211203-30-1011` | Conjunto sinfín | En `03 Diseno 3D/00 Obsoletos` |
| `211203-15-1012` | Tapa sinfín ciega | `03 Diseno 3D` |
| `211203-15-1013` | Tapa sinfín con retén | `03 Diseno 3D` |

### 3.4 Revisiones

1. Antes de cambiar una pieza o un plano, copia el archivo actual a la carpeta `00 Obsoletos` de su nivel.
2. Cambia la revisión del nombre (`R00` → `R01`) y usa **Reemplazar componentes** en los ensambles que la usan.
3. Llena el cuadro de revisiones del plano (revisión, cambio, responsable, fecha).
4. Guarda el PDF del plano en `02 Planos/01 Planos PDF`.

### 3.5 Propiedades para el carimbo

En cada pieza o ensamble: *Archivo → Propiedades → Personalizado*. Número de plano (el código completo), Descripción (nombre en español), Revisión, Dibujado por / fecha y Revisado por / fecha (Ing. Daniel Asturizaga). En la tabla de materiales del ensamble usa estas propiedades, no la columna "Part number".

---

## 4. Carpeta CAD: `2-solidworks/2112nn-Mandriladora/`

```
2112nn-Mandriladora/
├── 00 Obsoletos/                 ← versiones viejas (nada se borra)
├── 01 Implantacion/
│   └── 01 Obra civil/            ← piso, paredes, sala (sin código)
├── 02 Planos/                    ← .SLDDRW
│   ├── 01 Planos PDF/
│   └── 02 Planos cliente/        ← planos 20 y 21
├── 03 Diseno 3D/                 ← piezas y ensambles propios, todos en un nivel
│   └── 01 Estudio 3D/            ← piezas sin código o de reserva
├── 04 Componentes/               ← todo lo comprado o descargado
│   ├── 01 Motores y reductores/
│   ├── 02 Rodamientos y guias/
│   ├── 03 Transmision/
│   ├── 04 Tornilleria y retencion/
│   ├── 05 Herramientas de corte/
│   ├── 06 Soldadura TIG/
│   └── 07 Electrico y control/
├── ActualizarVariables.bat       ← doble clic para actualizar variables
├── ActualizarVariables.ps1       ← el script (no se edita)
├── 211203-30-1008-R00--UnidadDeGiro--VariablesMaestro.txt   ← el ÚNICO txt que se edita
└── 211203-30-1008-R00--UnidadDeGiro--VariablesPartes.txt    ← qué variables usa cada pieza
```

Cada nivel tiene su propia `00 Obsoletos`, para que salga primero al ordenar por nombre.

Hay una carpeta vacía `03 Diseno 3D/SolidWorks 24` que quedó del intento de conversión a 2024. No la uses.

### 4.1 Qué hay modelado hasta ahora (unidad de giro)

Piezas propias en `03 Diseno 3D`: eje hueco portacorona (1002), casquillo reductor (1003), tapa portarrodamiento (1004), casquillo separador (1006), tapa sinfín ciega (1012) y tapa sinfín con retén (1013).

Piezas propias en `04 Componentes/03 Transmision`: corona (1009) y tornillo sinfín (1010).

Componentes comerciales:

| Carpeta | Archivos |
|---|---|
| `01 Motores y reductores` | Motor WEG W22 100L B14T (y el `.zip` original del fabricante) |
| `02 Rodamientos y guias` | Rodamiento Timken 30205; rodamiento Timken 32014 (cono y copa) |
| `03 Transmision` | Acople de mandíbulas L100 (cubos D25 y D28, estrella NBR y su ensamble D28-D25; también el original de GrabCAD) |
| `04 Tornilleria y retencion` | Chavetas DIN 6885 (A8x7x28, B10x8x148, B14x9x140, B20x12x28), tornillos DIN 7984 e ISO 4762, prisionero ISO 4029 M6x16, retenes 25x40x7 y 70x85x8 |

Falta: el cuerpo de la unidad de giro (1005), el ensamble de la unidad de giro (30-1008), la barra (1001) y el portarrodamiento axial (1007). Los módulos y quién hace cada uno están en `2-solidworks/00-notas/ESPECIFICACION-MODULOS.md` (en ese archivo el módulo A y el C figuran a tu cargo).

---

## 5. Sistema de variables (.txt) y `ActualizarVariables.bat`

Las cotas principales de las piezas no se escriben a mano en cada pieza: salen de un solo archivo maestro. Así, si cambia por ejemplo el rodamiento, se cambia en un lugar y todas las piezas que dependen de él se actualizan.

### 5.1 Los archivos

| Archivo | Para qué |
|---|---|
| `211203-30-1008-R00--UnidadDeGiro--VariablesMaestro.txt` | Todas las variables (hoy 119). **Es el único que se edita.** |
| `211203-30-1008-R00--UnidadDeGiro--VariablesPartes.txt` | Una línea por pieza: su carpeta y qué variables necesita. |
| `<pieza>--Variables.txt` (al lado de cada pieza) | Lo genera el script. Quedan como **solo lectura**: no los edites. |

### 5.2 Formato del maestro

Una variable por línea, sin tildes ni símbolos raros:

```
"D_ROD_Ext" = 110 'Diametro exterior del rodamiento 32014
"D_EJH_AsientoRod" = "D_ROD_Int" 'Diametro del asiento de los rodamientos (k6)
```

- Nombre entre comillas, `=`, valor o ecuación, y un comentario después del apóstrofo `'`.
- El nombre sigue el patrón `Tipo_ELEMENTO_Detalle`: `D` diámetro, `L` longitud, `B` ancho, `H` altura, `T` espesor…, y el elemento en tres letras mayúsculas.
- Elementos usados hoy: `EJH` eje hueco, `CAS` casquillo reductor, `TAP` tapa portarrodamiento, `CUE` cuerpo, `SEP` casquillo separador, `COR` corona, `SIN` sinfín, `ROD` rodamiento, `LAI` lainas, `ARR` y `ARC` chavetas de arrastre.
- Una variable puede usar otras (`"D_EJH_AsientoRod" = "D_ROD_Int"`); el script agrega solas las que hagan falta.

### 5.3 Formato de `VariablesPartes`

```
03 Diseno 3D\211203-15-1004-R00--TapaPortarrodamiento = TAP
04 Componentes\03 Transmision\211203-15-1010-R00--TornilloSinfin = SIN, M_COR
```

- A la izquierda: la carpeta desde la raíz y el nombre de la pieza **sin** `.SLDPRT`.
- A la derecha: tres letras mayúsculas (todas las variables de ese elemento) o nombres completos de variables, separados por comas.
- Las líneas que empiezan con `#` son comentarios.

### 5.4 Cómo actualizar las variables

1. Edita `...VariablesMaestro.txt` (con el Bloc de notas o VS Code).
2. Si hay una pieza nueva, agrega su línea en `...VariablesPartes.txt`.
3. Doble clic en `ActualizarVariables.bat`.
4. El script revisa todo (variables repetidas, tildes, formato, variables o carpetas que no existen). **Si encuentra un error, lo muestra en rojo y no cambia ningún archivo.** Si todo está bien, escribe el `--Variables.txt` de cada pieza y muestra "Listo" en verde.
5. En SolidWorks, en cada pieza afectada: **Ecuaciones → Importar** el `--Variables.txt` de la pieza → reemplazar → **Ctrl+B** para reconstruir.

Importante:

- En las ecuaciones de SolidWorks, la opción **"Vincular a archivo externo" (Link to external file) debe estar desmarcada**. Con el vínculo activo, SolidWorks reescribía y borraba el txt.
- Si mueves una pieza de carpeta, cambia su línea en `VariablesPartes` y vuelve a ejecutar el `.bat`.
- Las líneas propias de una pieza (por ejemplo cotas `D1@...` que no están en el maestro) se conservan al actualizar.

---

## 6. Resumen rápido

1. Instala SolidWorks 2025 (Universo de Mecatrónica).
2. `git clone`, y luego siempre `git pull` → trabajar → `git add -A` → `git commit` → `git push`.
3. Avisa qué pieza abres; no trabajemos los dos la misma.
4. Nombres: `211203-TT-10CC-Rnn--Nombre`; los comprados sin código.
5. Las cotas se cambian en el maestro de variables y se aplican con `ActualizarVariables.bat`.
6. No se borra nada: lo viejo a `00 Obsoletos`, lo que sobra a `_to_delete`.
