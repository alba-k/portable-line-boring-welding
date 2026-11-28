# Copia para cargas CAE (carcasa 1007 + espejo)

Estado (27-11-2026): copia lista, **estudios NO creados**: el complemento SOLIDWORKS Simulation no está disponible por API en este SolidWorks (ver abajo).

## Archivos (copia autónoma; el original `analisis cae\union carcasas_analisis cae.SLDASM` no se tocó)
- `union carcasas_cargas.SLDASM` -> referencia SOLO a las dos piezas `_cargas` de esta carpeta.
- `211203-30-1007-R00--SubensambleCarcasaGiro_cargas.SLDPRT` (config MitadB_Espejo)
- `Mirror211203-30-1007-R00--SubensambleCarcasaGiro_cargas.SLDPRT` (config MitadB_Espejo)

## Qué hay en el ensamble
Solo 2 piezas (las dos mitades). NO hay barra Ø35 (15-1001/1026), ni tornillos M6x70, ni pasadores Ø6, ni rodamientos. Material de ambas: "Steel" (no Al 6061-T6: hay que cambiarlo en la copia).

## Marco guía (plano 15-1005 R03) vs SolidWorks
Origen guía = eje de la corona = asm (X=0, Y=-35,51, Z=1099,25) mm.
Eje guía  ->  eje del ensamble: **X_g = +Z_asm, Y_g = +X_asm, Z_g = +Y_asm** (derecho).
Comprobado por rasgos (no por suposición):
- Hombros de la corona a ±33 (Ø110 de 33 a 51,5), centro 42,25 (guía 42,5). OK.
- Hombros del sinfín en ±83,25 con asiento Ø52. OK.
- Caras de Z_g=+150 y Z_g=-108 coinciden con los extremos Y_asm (+114,49 / -143,51).
- Disco Ø160 (R80) y 4 agujeros Ø5 (M6) en X_g=-99,25 (lado motor = -X). OK.
- 18 agujeros Ø6,6 con contrataladro Ø11 (9 por mitad, alineados) = los 9 M6x70. OK.
Dudas: el signo de X_g depende de que el disco sea el lado motor (coincide con "motor hacia -X").

## Diferencias guía vs modelo (NO inventadas, a decidir)
1. Los 4 M8 de la cara Z=+150 (X=±75, Y=-35/+40) NO existen: en esa cara hay 4 agujeros Ø4,2 (M5) en X=±50, Y=±26. Los Ø8,5 (M8) están en Z=-108 (X=0, Y=±8) y en el extremo X=+99,25 (Y=±7, Z=-20 y +60).
2. En Z=-108 hay 4 agujeros Ø5 (M6) en X=±80, Y=±36, no 4 M5.
3. Asiento Ø110 lado +Y: modelo centro 42,25 (simétrico); guía dice 38,5.
4. Resto de la carcasa (guía 1005) vs 1007: ancho en Y_g ±52,5, X_g ±99,25.

## Cargas en ejes del ensamble (sentido de giro SUPUESTO, Wt en +X_g)
X_g=+Z_asm, Y_g=+X_asm, Z_g=+Y_asm. Vectores listos para aplicar:
| Guía | Dónde | Fuerza en ejes guía | En ejes ensamble (X,Y,Z)_asm |
|---|---|---|---|
| Rodamiento -Y, asiento Ø110 (Y_g=-42,5) | mitad espejo (X_asm<0) | 226 N +X_g, 12 N +Z_g | Z:+226, Y:+12 |
| Rodamiento +Y, asiento Ø110 (Y_g=+38,5) | mitad 1007 (X_asm>0) | 249 N +X_g, 185 N -Z_g | Z:+249, Y:-185 |
| Axial 95 N +Y_g sobre hombro Y_g=-33 | cara anular X_asm=-33 (mitad espejo) | +Y_g | X:+95 |
| Sinfín hombro X_g=+83,25 | cara anular Z_asm=+83,25 (x2 mitades) | 475 N -X_g | Z:-475 |
| Sinfín asientos Ø52, radial | 2 asientos | 173 N +Z_g, mitad y mitad | Y:+86,5 c/u |
| Sinfín axial 95 N -Y_g, mitad y mitad | 2 asientos | -Y_g | X:-47,5 c/u |
| Torque 9,5 N·m eje X_g | cara disco Z_asm=-99,25 (4 Ø5) | 9,5 N·m | eje Z_asm (sentido a confirmar con regla de la mano derecha) |
Sujeción: 4 agujeros de la cara Z_g=+150 (Ø4,2 en X=±50, Y=±26) en lugar de los M8 de la guía -> pendiente.
Suma por eje: X_g 475-475=0 ok, Z_g 173-173=0 ok, Y_g 95-95=0 ok (las 3 del guía); los radiales de los Ø110 no suman cero entre sí (226+249 en X_g) porque los equilibran el sinfín y la sujeción; revisar.

## Por qué no hay estudios
`SldWorks.GetAddInObject("SldWorks.Simulation")` devuelve un objeto vacío y `LoadAddIn(cosworks.dll)` falla (-1). El complemento no está registrado en HKLM\SOFTWARE\SolidWorks\AddIns (solo se listan Composer, Auto Drawings, XPS, Presentation Manager, 3DEXPERIENCE). Puede que esta instalación no tenga licencia de Simulation. No registré nada en el sistema.
