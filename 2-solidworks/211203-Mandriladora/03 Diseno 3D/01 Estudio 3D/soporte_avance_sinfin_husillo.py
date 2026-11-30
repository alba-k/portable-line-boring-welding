# Soporte unico de exhibicion del AVANCE: 4 rodamientos
#   2 x 6000-2RS (sinfin 1014: 10 x 26 x 8)  y  2 x 7201 (eje de la corona 1017: 12 x 32 x 10)
# Generado por CadQuery. Sin dientes: el engrane se resuelve en SolidWorks.
# Sinfin paralelo a X; eje de la corona (husillo) paralelo a Y; separacion A en Z.
import cadquery as cq

# ---- Medidas tomadas de los TXT del avance ----
M_COR, Z_COR = 2.0, 30
A_SIN_COR = (M_COR * Z_COR + 10 * M_COR) / 2          # 40 mm (verificado: (60+20)/2)
D_ROD_SIN_EXT, T_ROD_SIN = 26.0, 8.0                   # 6000-2RS [1014]
L_SIN_ROSCA, L_SIN_LIBRE = 32.0, 8.0                   # [1014]
D_COR_PRIM = M_COR * Z_COR                             # 60 (radio de la corona 30)
D_ROD_EJA_EXT, T_ROD_EJA = 32.0, 10.0                  # 7201 [1017]
B_COR = 16.0                                           # ancho de la corona 1015 [1017]

# ---- Supuestos (CONFIRMAR) ----
H_CORONA_AVANCE = 60.0                                 # altura del eje de la corona/husillo sobre la base: PROVISIONAL
H_SINFIN = H_CORONA_AVANCE + A_SIN_COR                 # 100: altura del eje del sinfin
WALL = 5.0                                             # espesor de pared alrededor de cada rodamiento
BASE_T = 8.0

# Posiciones de los rodamientos
X_SIN = (L_SIN_ROSCA + 2 * (L_SIN_LIBRE + T_ROD_SIN / 2)) / 2   # 28: centro de cada 6000 desde el centro del sinfin
Y_EJA = (B_COR / 2) + T_ROD_EJA / 2                              # 13: centro de cada 7201 desde la corona


def cyl(r, h, p, d):
    return cq.Workplane().add(cq.Solid.makeCylinder(r, h, cq.Vector(*p), cq.Vector(*d)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane().box(x1 - x0, y1 - y0, z1 - z0).translate(
        ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


# Base
body = box(-X_SIN - 12, X_SIN + 12, -25, 25, 0, BASE_T)

# Alojamientos del sinfin (eje X): anillos 13/18 y columnas
R6_IN, R6_OUT = D_ROD_SIN_EXT / 2, D_ROD_SIN_EXT / 2 + WALL
for sx in (-1, 1):
    xc = sx * X_SIN
    body = body.union(box(xc - T_ROD_SIN / 2 - 2, xc + T_ROD_SIN / 2 + 2, -R6_OUT, R6_OUT, BASE_T, H_SINFIN))
    body = body.union(cyl(R6_OUT, T_ROD_SIN + 4, (xc - (T_ROD_SIN + 4) / 2, 0, H_SINFIN), (1, 0, 0)))

# Alojamientos del eje de la corona (eje Y): anillos 16/21 en y = +-13, columnas que no tocan la corona
R7_IN, R7_OUT = D_ROD_EJA_EXT / 2, D_ROD_EJA_EXT / 2 + WALL
for sy in (-1, 1):
    yc = sy * Y_EJA
    body = body.union(cyl(R7_OUT, T_ROD_EJA, (0, yc - T_ROD_EJA / 2, H_CORONA_AVANCE), (0, 1, 0)))
    y0, y1 = sorted([sy * (B_COR / 2), sy * (R7_OUT)])
    body = body.union(box(-12, 12, y0, y1, BASE_T, H_CORONA_AVANCE))

# Hueco de la corona (diametro 60, espesor 16): se deja libre
body = body.cut(cyl(D_COR_PRIM / 2 + 1, B_COR + 2, (0, -B_COR / 2 - 1, H_CORONA_AVANCE), (0, 1, 0)))

# Taladros de los rodamientos
for sx in (-1, 1):
    body = body.cut(cyl(R6_IN, 200, (sx * X_SIN - 100, 0, H_SINFIN), (1, 0, 0)))
body = body.cut(cyl(R7_IN, 200, (0, -100, H_CORONA_AVANCE), (0, 1, 0)))

result = body
if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "soporte_avance_sinfin_husillo.stl"
    cq.exporters.export(result, out)
    cq.exporters.export(result, out.rsplit(".", 1)[0] + ".step")
    print("STL y STEP escritos:", out, "| H_SINFIN =", H_SINFIN, "| X_SIN =", X_SIN, "| Y_EJA =", Y_EJA)
