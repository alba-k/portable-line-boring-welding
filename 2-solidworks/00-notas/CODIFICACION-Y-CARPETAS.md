# Codificación de planos y estructura de carpetas CAD

*Creado el 01-11-2026* a partir de la clase grabada del Ing. Daniel Asturizaga ("codificación de planos", ejemplo del "burrito de carga").
**Pendiente:** el código de grupo `nn` todavía no está asignado. Cuando el docente lo dé, reemplazar `nn` en el nombre de la carpeta y en todos los códigos.

## 1. Estructura del código

```
2112nn-15-1001 R00
│   │  │  │ │   └── Revisión (R00, R01, R02…)
│   │  │  │ └────── Contador de plano (2 dígitos). 00 = conjunto general
│   │  │  └──────── Código de zona (2 dígitos). Un solo lugar por proyecto → siempre 10
│   │  └─────────── Código de plano (tipo)
│   └────────────── nn = código de grupo (lo da el docente)
└────────────────── 211 = materia (IMT-211) · 2 = semestre 2
```

| Código de plano | Tipo |
|---|---|
| `15` | Fabricación / pieza |
| `20` | Plano de cliente |
| `21` | Plano de layout |
| `30` | Ensamble / conjunto |
| `31` | Implantación general (usado en la clase para el ensamble de la máquina en la sala) |

## 2. Ejemplos (como en la clase)

| Código | Qué es |
|---|---|
| `2112nn-30-1000 R00 Mandriladora` | Conjunto general de la máquina (contador 00) |
| `2112nn-30-1001 R00 <subensamble>` | Primer subensamble |
| `2112nn-15-1001 R00 <pieza>` | Primera pieza de fabricación |
| `2112nn-31-1000 R00 Implantacion general` | Máquina puesta en la obra civil |

Formato del nombre de archivo: `código` + espacio + `R00` + espacio + nombre en español. Ej.: `2112nn-15-1001 R00 Barra de mandrinar.SLDPRT`.

En la clase, piezas y subensambles usaron el mismo contador (`15-1001` y `30-1001`): el contador va por tipo de plano. Al ordenar por nombre salen primero las piezas (15) y luego los conjuntos (30).

## 3. Qué se codifica y qué no

- **Sí:** piezas que fabricamos (BOM tipo "Fabricada"), subensambles, conjunto general e implantación general.
- **No:** componentes comerciales (motores, rodamientos, tornillos, antorcha, PLC…), soldaduras de estudio y la obra civil (piso, paredes, sala).

## 4. Carpetas (`2-solidworks/2112nn-Mandriladora/`)

El `00 Obsoletos` va primero en cada nivel para que salga arriba al ordenar. **Nada se borra:** lo que deja de servir va a Obsoletos para conservar el historial.

| Carpeta | Qué va |
|---|---|
| `00 Obsoletos` | Lo que ya no se usa, a nivel de proyecto. |
| `01 Implantacion` | Ensamble de la máquina puesta en su entorno (`31-1000`). Sirve para el plano de layout, el de cliente y el de ubicación de equipos. |
| `01 Implantacion/01 Obra civil` | Piso, paredes y sala (sin código). |
| `02 Planos` | Planos de SolidWorks (.SLDDRW). |
| `02 Planos/01 Planos PDF` | PDF exportados de cada plano y revisión. |
| `02 Planos/02 Planos cliente` | Planos de cliente (20) y de layout (21). |
| `03 Diseno 3D` | Todas las piezas y ensambles propios codificados, en un solo nivel. |
| `03 Diseno 3D/01 Estudio 3D` | Piezas sin código que se ven en el 3D o que podrían servir más adelante (soldaduras, versiones alternativas). |
| `04 Componentes` | Todo lo que se compra o se descarga, ordenado por tipo (ver abajo). |

Subcarpetas de `04 Componentes`, según el BOM:

| Subcarpeta | Ítems del BOM |
|---|---|
| `01 Motores y reductores` | C1, C1R, C2, D5 |
| `02 Rodamientos y guias` | A3, C7, D2, D3, D8, D11 |
| `03 Transmision` | C3, C4, C5, D4, D6 |
| `04 Tornilleria y retencion` | A5, A6, B5, B6, D9 (si no están en Toolbox) |
| `05 Herramientas de corte` | B4 |
| `06 Soldadura TIG` | E2, E3 |
| `07 Electrico y control` | C10, D10, E4–E10 |

La polea C4 es comercial pero se mecaniza el cubo: si se modifica, la versión modificada se codifica como pieza (15) en `03 Diseno 3D`.

## 5. Control de revisiones

1. Antes de cambiar una pieza o plano en R00, copiar el archivo actual a `00 Obsoletos` de su carpeta.
2. Renombrar el archivo de trabajo a `R01` y usar **Reemplazar componentes** en los ensambles que la usan.
3. Llenar el cuadro de revisiones del plano (revisión, descripción del cambio, responsable, fecha).
4. Guardar el PDF y moverlo a `02 Planos/01 Planos PDF`.

## 6. Propiedades personalizadas (para que el carimbo se llene solo)

En cada pieza o ensamble: *Archivo → Propiedades → Personalizado*.

| Propiedad | Valor |
|---|---|
| Número de plano / número de parte | El código completo, ej. `2112nn-15-1001 R00` |
| Descripción | Nombre en español de la pieza |
| Revisión | `00` |
| Dibujado por / fecha | Quien hace el plano y la fecha del plano (no cambian con las revisiones) |
| Revisado por / fecha | Ing. Daniel Asturizaga |

En la tabla de materiales del plano de ensamble, usar las columnas de propiedad personalizada (número de plano, descripción, cantidad), no la de "Part number".
