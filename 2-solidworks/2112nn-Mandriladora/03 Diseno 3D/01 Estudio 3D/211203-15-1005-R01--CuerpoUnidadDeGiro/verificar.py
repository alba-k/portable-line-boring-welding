# Verificacion R00: exporta los STEP (en el marco del ensamble 1001, con color) y calcula interferencias.
# 1) piezas aproximadas en el marco de la pieza; 2) linterna REAL del 1001 (transformacion medida) y base en el marco global.
import os, sys, json
import cadquery as cq
from carcasa_giro import *

OUT = HERE
COMP = os.path.abspath(os.path.join(HERE, "..", "..", "..", "04 Componentes", "01 Motores y reductores"))
LIN = os.path.join(COMP, "211203-15-1024-R05--LinternaMotorGiro--Centrado.step")
STEPDIR = os.path.abspath(os.path.join(HERE, "..", ".."))        # 03 Diseno 3D (para los STEP finales: archivos NUEVOS)
COPIAR_A_3D = os.environ.get("COPIAR_A_3D", "1") == "1"

body, A, B = build_halves()
base = build_base()


def ring(r_out, r_in, p0, d, h):
    s = cq.Workplane().add(cq.Solid.makeCylinder(r_out, h, V(*p0), V(*d)))
    if r_in > 0:
        s = s.cut(cq.Workplane().add(cq.Solid.makeCylinder(r_in, h, V(*p0), V(*d))))
    return s


def fuse(*parts):
    r = parts[0]
    for p in parts[1:]:
        r = r.union(p)
    return r


ax, ay = (1, 0, 0), (0, 1, 0)
XB = L_SIN_ROSCA / 2 + L_SIN_LIBRE
x_izq, x_der = -(L_SIN_ROSCA / 2 + (L_SIN_LIBRE + T_ROD_SIN + 58.75)), L_SIN_ROSCA / 2 + L_SIN_LIBRE + T_ROD_SIN + 3.75
worm = fuse(cyl(D_SIN_EXT / 2, (-L_SIN_ROSCA / 2, 0, Z_SIN), ax, L_SIN_ROSCA),
            cyl(D_SIN_HOMBRO / 2, (-XB, 0, Z_SIN), ax, XB - L_SIN_ROSCA / 2),
            cyl(D_SIN_HOMBRO / 2, (L_SIN_ROSCA / 2, 0, Z_SIN), ax, XB - L_SIN_ROSCA / 2),
            cyl(12.5, (x_izq, 0, Z_SIN), ax, -x_izq - XB), cyl(12.5, (XB, 0, Z_SIN), ax, x_der - XB))
cups_sin = fuse(ring(R_ASIENTO_SIN, 12.5, (X_COPA_INT, 0, Z_SIN), ax, C_ROD_SIN),
                ring(R_ASIENTO_SIN, 12.5, (-X_COPA_DEL, 0, Z_SIN), ax, C_ROD_SIN))
t1013 = fuse(ring(45, 13, (-X_CARA - T_TAP_SIN_BRIDA, 0, Z_SIN), ax, T_TAP_SIN_BRIDA),
             ring(R_ASIENTO_SIN, 22, (-X_CARA, 0, Z_SIN), ax, L_TAP_SIN_ESPIGA))
t1012 = fuse(cyl(45, (X_CARA, 0, Z_SIN), ax, T_TAP_SIN_BRIDA), ring(R_ASIENTO_SIN, 0, (X_CARA - L_TAP_SIN_ESPIGA, 0, Z_SIN), ax, L_TAP_SIN_ESPIGA))
Y0 = Y_EJE_DESP - L_EJH_TOTAL / 2
y_cn, y_cp = Y_COPA_DEL_N, Y_COPA_DEL_P
coll_a, coll_b = Y_EJE_DESP + (L_EJH_TOTAL / 2 - L_EJH_TRAMOROD) - L_EJH_COLLAR + L_EJH_COLLAR * 0, 0
# collar hacia +Y (SIGNO_COLLAR=1): collar [15, 23], separador [-27, -15]
col0 = (B_COR / 2) if g("SIGNO_COLLAR") > 0 else -(B_COR / 2) - L_EJH_COLLAR
sep0 = -(B_COR / 2) - L_SEP if g("SIGNO_COLLAR") > 0 else (B_COR / 2)
eje = fuse(ring(35, 25, (0, Y0, 0), ay, L_EJH_TOTAL),
           ring(D_EJH_COLLAR / 2, 25, (0, col0, 0), ay, L_EJH_COLLAR),
           ring(D_EJH_ASIENTO_COR / 2, 25, (0, min(sep0, -B_COR / 2), 0), ay, B_COR + L_SEP),
           ring(D_EJH_COLLAR / 2, 25, (0, sep0, 0), ay, L_SEP))
corona = ring(D_COR_EXT / 2, D_EJH_ASIENTO_COR / 2, (0, -B_COR / 2, 0), ay, B_COR)
cups_cor = fuse(ring(D_ROD_EXT / 2, 35, (0, Y_COPA_DEL_N, 0), ay, C_ROD), ring(D_ROD_EXT / 2, 35, (0, Y_COPA_INT_P, 0), ay, C_ROD))
t1004 = fuse(ring(D_TAP / 2, 36, (0, Y_CARA_N - T_LAI - T_TAP, 0), ay, T_TAP), ring(D_ROD_EXT / 2, 36, (0, Y_CARA_N - T_LAI, 0), ay, L_TAP_ESPIGA),
             ring(D_TAP / 2, 36, (0, Y_CARA_P + T_LAI, 0), ay, T_TAP), ring(D_ROD_EXT / 2, 36, (0, Y_CARA_P + T_LAI - L_TAP_ESPIGA, 0), ay, L_TAP_ESPIGA))
proxies = {"sinfin 1010": worm, "copas 30205": cups_sin, "tapa 1013": t1013, "tapa 1012": t1012, "eje hueco 1002": eje,
           "corona 1009": corona, "copas 32014X": cups_cor, "tapas 1004": t1004}


def common(a, b):
    try:
        r = a.intersect(b)
        return sum(s.Volume() for s in r.val().Solids()) if r.vals() else 0.0
    except Exception:
        return float("nan")


print("=== 1) marco de la pieza: carcasa vs piezas aproximadas (mm3 de volumen comun) ===")
bad = 0
for n, p in proxies.items():
    va, vb = common(A, p), common(B, p)
    flag = "  <<<<" if (va > 1 or vb > 1) else ""
    bad += bool(flag)
    print(f"{n:16s} A:{va:10.1f}  B:{vb:10.1f}{flag}")
AB = A.union(B)
print("holguras minimas (mm):", {n: round(AB.val().distance(p.val()), 2) for n, p in proxies.items() if n in ("sinfin 1010", "corona 1009", "eje hueco 1002")})

# --- marco del ensamble 1001: carcasa, base y linterna REAL
Ag, Bg = a_global(A.val()), a_global(B.val())
carc_g = cq.Workplane().add(cq.Compound.makeCompound([Ag, Bg]))
# transformacion de la linterna medida en el 1001 (API, 25-11-2026): R filas, T mm
R = [[0.9889, -0.1488, 0.0], [-0.1488, -0.9889, 0.0], [0.0, 0.0, -1.0]]
asm = json.load(open(os.path.join(HERE, "medidas_1001.json"))) if os.path.exists(os.path.join(HERE, "medidas_1001.json")) else None
if asm:
    for c in asm:
        if "LinternaMotorGiro" in c["name"] and "/" not in c["name"]:
            t = c["t"]; R = [[t[0], t[1], t[2]], [t[3], t[4], t[5]], [t[6], t[7], t[8]]]; T = [x * 1000 for x in t[9:12]]
else:
    T = [0.0, 0.0, 342.27]
lin = rigid(cq.importers.importStep(LIN).val(), R, T)
lin_wp = cq.Workplane().add(lin)
motor_proxy = cq.Workplane().add(cq.Solid.makeCylinder(99.3, 658.6 - T[2], V(0, 0, T[2]), V(0, 0, 1)))
print("\n=== 2) marco del ensamble 1001 ===")
print("carcasa (cara del lado motor, Zg) =", round(ZG_FILETE + X_CARA, 2), " linterna: cara de la carcasa Zg =", round(T[2] - 128.07, 2),
      "-> hueco =", round((ZG_FILETE + X_CARA) - (T[2] - 128.07), 2), "mm (negativo = la linterna 1024 queda corta: llega a Zg = 214,2 y la cara esta en 208,5)")
print("distancia minima carcasa-linterna:", round(carc_g.val().distance(lin), 2), "mm ; volumen comun:", round(common(carc_g, lin_wp), 1))
print("base x carcasa:", round(common(base, carc_g), 1), " base x linterna:", round(common(base, lin_wp), 1), " base x motor(cilindro R99,3):", round(common(base, motor_proxy), 1))
print("distancia base - motor:", round(base.val().distance(motor_proxy.val()), 2), " base - carcasa:", round(base.val().distance(carc_g.val()), 2))

# --- alineacion de los 4 M6: centros de agujeros de la linterna (marco global) contra los de la carcasa
import numpy as np
Rl = np.array(R)
lin_h = [Rl @ np.array([D_M6_CIRC / 2 * math.cos(math.radians(45 + 90 * k)), D_M6_CIRC / 2 * math.sin(math.radians(45 + 90 * k)), 0]) for k in range(4)]
car_h = []
for k in range(4):
    a = math.radians(A_M6 + 90 * k)
    y, z = D_M6_CIRC / 2 * math.cos(a), D_M6_CIRC / 2 * math.sin(a)       # (Y_pieza, Z_pieza - 100)
    car_h.append(np.array([y, -z, 0]))                                      # Xg = Y ; Yg = -(Z-100)
dmax = max(min(np.linalg.norm(c[:2] - l[:2]) for l in lin_h) for c in car_h)
print("M6: desfase maximo entre agujeros de la carcasa y de la linterna:", round(dmax, 3), "mm  (A_M6 =", round(A_M6, 2), ")")
# --- exportacion STEP con color (marco del ensamble)
AL, AL2, STEEL = cq.Color(0.72, 0.76, 0.82), cq.Color(0.60, 0.67, 0.78), cq.Color(0.35, 0.36, 0.40)
STEP_C = "211203-15-1005-R00--CuerpoUnidadDeGiro.step"
STEP_B = "211203-15-1025-R01--BaseCunaMotorGiro.step"
a1 = cq.Assembly(name="211203-15-1005-R00")
a1.add(Ag, name="1005-R00-A-MitadA", color=AL); a1.add(Bg, name="1005-R00-B-MitadB", color=AL2)
a1.save(os.path.join(OUT, STEP_C), "STEP")
a2 = cq.Assembly(name="211203-15-1025-R01")
a2.add(base.val(), name="BaseCunaMotorGiro", color=STEEL)
a2.save(os.path.join(OUT, STEP_B), "STEP")
ver = cq.Assembly(name="Verificacion-1005R00")
ver.add(Ag, name="Carcasa mitad A", color=AL); ver.add(Bg, name="Carcasa mitad B", color=AL2)
ver.add(base.val(), name="Base 1025", color=STEEL); ver.add(lin, name="Linterna 1024 (posicion real del 1001)", color=cq.Color(0.2, 0.45, 0.8))
cols = {"sinfin 1010": (0.85, 0.65, 0.2), "copas 30205": (0.8, 0.2, 0.2), "tapa 1013": (0.3, 0.6, 0.3), "tapa 1012": (0.3, 0.6, 0.3),
        "eje hueco 1002": (0.9, 0.5, 0.2), "corona 1009": (0.8, 0.7, 0.3), "copas 32014X": (0.8, 0.2, 0.2), "tapas 1004": (0.3, 0.6, 0.3)}
for n, p in proxies.items():
    ver.add(a_global(p.val()), name=n, color=cq.Color(*cols[n]))
ver.save(os.path.join(OUT, "211203-15-1005-R00--Verificacion.step"), "STEP")
if COPIAR_A_3D:                                  # archivos NUEVOS en 03 Diseno 3D (no se sobreescribe nada)
    import shutil
    for f in (STEP_C, STEP_B, "211203-15-1005-R00--CuerpoUnidadDeGiro--Variables.txt"):
        dst = os.path.join(STEPDIR, f)
        if os.path.exists(dst) and os.environ.get("SOBRESCRIBIR_MIOS", "0") != "1":
            print("YA EXISTE, no se copia:", dst)
        else:
            shutil.copy2(os.path.join(OUT, f), dst); print("copiado a 03 Diseno 3D:", f)

print("masa carcasa Al 6061:", round((A.val().Volume() + B.val().Volume()) * 2.70e-6, 2), "kg ; masa base acero:", round(base.val().Volume() * 7.85e-6, 1), "kg")
print("RESULTADO: interferencias en el marco de la pieza:", "NINGUNA" if not bad else f"{bad} pares con interferencia")
for nm, s in (("A", Ag), ("B", Bg), ("base", base.val())):
    cq.exporters.export(cq.Workplane().add(s), os.path.join(HERE, f"_tmp_{nm}.stl"), tolerance=0.2, angularTolerance=0.15)
cq.exporters.export(lin_wp, os.path.join(HERE, "_tmp_linterna.stl"), tolerance=0.5, angularTolerance=0.2)
