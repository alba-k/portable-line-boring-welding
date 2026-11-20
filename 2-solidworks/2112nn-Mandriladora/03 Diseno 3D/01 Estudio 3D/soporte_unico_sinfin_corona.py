# Soporte unico de exhibicion: 4 rodamientos (2 x 30205 sinfin 1010, 2 x 32014 eje portacorona 1002)
# Generado por CadQuery. Sin dientes: el engrane se resuelve en SolidWorks.
# Ejes: sinfin paralelo a X; eje de la corona paralelo a Y; separacion entre ejes en Z.
import cadquery as cq

# ---- Medidas tomadas de los TXT del proyecto ----
A_SIN_COR   = 100.0   # distancia entre ejes (M4, Z40, q10): (160+40)/2 [1010 y 1002]
D_ROD_SIN   = 52.0    # 30205 Ext [1010]
T_ROD_SIN   = 16.25   # 30205 ancho [1010]
L_SIN_ROSCA = 60.0    # tramo roscado [1010]
L_SIN_LIBRE = 50.0    # tramo D32 [1010]
D_ROD_COR   = 110.0   # 32014 Ext [1002 / Maestro]
T_ROD_COR   = 25.0    # 32014 ancho [1002]
L_EJH_TRAMO = 45.0    # T_ROD + reten 20 [1002]
L_EJH_COLLAR= 8.0     # [1002]
L_EJH_CORTRAMO = 42.0 # B_COR 30 + L_SEP 12 [1002]

# ---- Supuestos (CONFIRMAR) ----
H_CORONA    = 85.0    # altura del eje de la corona/barra sobre la base (H_CUE_Base, VARIABLES-GLOBALES)
H_SINFIN    = H_CORONA + A_SIN_COR   # altura del eje del sinfin: supuesto, falta confirmar con el motor
WALL        = 6.0     # espesor de pared
BASE_T      = 10.0    # espesor de la base
MARGEN_X    = 12.0    # ancho de la columna del sinfin
MARGEN_Y    = 34.0    # media anchura de la columna del sinfin
BASE_Y      = 55.0    # media anchura de la base

# Posiciones de rodamientos
C_SIN_ROD = L_SIN_ROSCA + 2 * (L_SIN_LIBRE + T_ROD_SIN / 2)   # 176.25 entre centros
X_SIN = C_SIN_ROD / 2                                          # +-88.125
Y_COR = (2 * L_EJH_TRAMO + L_EJH_COLLAR + L_EJH_CORTRAMO) / 2 - (20 + T_ROD_COR / 2)  # 75/2 = 37.5


def cyl(r, h, p, d):
    return cq.Workplane().add(cq.Solid.makeCylinder(r, h, cq.Vector(*p), cq.Vector(*d)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane().box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


# Base
body = box(-X_SIN - MARGEN_X, X_SIN + MARGEN_X, -BASE_Y, BASE_Y, 0, BASE_T)

# Alojamientos del sinfin (eje X): anillos 26/34 y columnas
L_SIN_ANILLO = T_ROD_SIN + 2 * 3
R_SIN_IN, R_SIN_OUT = D_ROD_SIN / 2, D_ROD_SIN / 2 + WALL
for sx in (-1, 1):
    xc = sx * X_SIN
    body = body.union(box(xc - MARGEN_X, xc + MARGEN_X, -MARGEN_Y, MARGEN_Y, BASE_T, H_SINFIN))
    body = body.union(cyl(R_SIN_OUT, L_SIN_ANILLO, (xc - L_SIN_ANILLO / 2, 0, H_SINFIN), (1, 0, 0)))

# Alojamientos de la corona (eje Y): anillos 55/63 y bloque central
L_COR_ANILLO = T_ROD_COR + 6
R_COR_IN, R_COR_OUT = D_ROD_COR / 2, D_ROD_COR / 2 + WALL
for sy in (-1, 1):
    yc = sy * Y_COR
    body = body.union(cyl(R_COR_OUT, L_COR_ANILLO, (0, yc - L_COR_ANILLO / 2, H_CORONA), (0, 1, 0)))
body = body.union(box(-30, 30, -Y_COR - L_COR_ANILLO / 2, Y_COR + L_COR_ANILLO / 2, BASE_T, H_CORONA))

# Taladros de los rodamientos
for sx in (-1, 1):
    body = body.cut(cyl(R_SIN_IN, 200, (sx * X_SIN - 100, 0, H_SINFIN), (1, 0, 0)))
body = body.cut(cyl(R_COR_IN, 300, (0, -150, H_CORONA), (0, 1, 0)))

# Taladros de montaje en la base (M5, 5.5)
for sx in (-1, 1):
    for sy in (-1, 1):
        body = body.cut(cyl(2.75, 40, (sx * (X_SIN + MARGEN_X - 6), sy * (BASE_Y - 6), -5), (0, 0, 1)))

result = body
if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "soporte_unico_sinfin_corona.stl"
    cq.exporters.export(result, out)
    cq.exporters.export(result, out.rsplit(".", 1)[0] + ".step")
    print("STL y STEP escritos:", out, "| H_SINFIN =", H_SINFIN, "| X_SIN =", X_SIN, "| Y_COR =", Y_COR)
