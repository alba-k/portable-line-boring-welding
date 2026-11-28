# Verificacion de la carcasa del avance (1022) y la brida (1011) contra las piezas REALES del 1004 R01.
# Las piezas se exportaron como copias a una carpeta temporal (no se toco ningun archivo de SolidWorks).
# Uso: python -I verificar_avance.py <carpeta_scratch>   (carpeta con r01.json, inner.py y parts\*.step)
import sys, json
import numpy as np
import cadquery as cq

SC = sys.argv[1]
import os
sys.path.insert(0, SC)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inner import inner, load, place, R01     # noqa: E402
import carcasa_avance as C                     # noqa: E402

YW, ZW = C.YW, C.ZW
parts = inner()

# --- motor: se re-orienta con la brida cuadrada alineada a los ejes (en el 1004 R01 esta girado 9,7 grados).
#     x_g = -x_s - 212,16 ; y_g = (y_s - 11,55) + 100 ; z_g = -(z_s - 29,45) - 25  (giro de 180 grados sobre Y: conector hacia -Y)
mot_key = [k for k in parts if "MotorPaso" in k][0]
mot = load("MotorPaso--CS-M22313WP--Leadshine.step")
R = [-1, 0, 0, 0, 1, 0, 0, 0, -1]            # columnas de la matriz (convencion SolidWorks usada en inner.place)
M = np.diag([-1.0, 1.0, -1.0])
T = [-212.16 + 0 + 0, 0, 0]
# punto (xs,ys,zs) -> (-xs-212.16, ys-11.55+100, -(zs-29.45)-25)
mm = cq.Matrix([[-1, 0, 0, -212.16], [0, 1, 0, YW - 11.55], [0, 0, -1, ZW + 29.45]])
parts[mot_key] = mot.transformGeometry(mm)

res = {}
shells = {"Parte A": C.parte_a.val(), "Parte B": C.parte_b.val(), "Brida motor": C.brida.val()}
print("== Interferencias (volumen de la interseccion, mm3; debe ser 0) ==")
bad = 0
for name, s in parts.items():
    short = name.split("/")[-1]
    row = []
    for hn, h in shells.items():
        try:
            v = h.intersect(s).Volume()
        except Exception as e:
            v = float("nan")
        if v > 1e-3 or v != v:
            bad += 1
        row.append(f"{hn}={v:8.3f}")
    print(f"{short[:48]:48s}", "  ".join(row))
print("Interferencias encontradas:", bad)

print("\n== Distancias minimas carcasa/brida -> pieza movil (mm) ==")
for key in ("SinfinAvance", "CoronaAvance", "EjeCoronaAvance", "7201", "6000", "Tuerca-KM1", "Arandela-MB1", "Acople--MJC25-10", "Acople--MJC25-8", "Arana", "MotorPaso", "TapaSinfinAvance"):
    for name, s in parts.items():
        seg = name.split("/")[-1]
        if (key in ("CoronaAvance", "SinfinAvance") and seg.startswith("211203-15-10") and key in seg and "Eje" not in seg) or (key not in ("CoronaAvance", "SinfinAvance") and key in seg):
            d = min(h.distance(s) if hasattr(h, "distance") else h.distance_to(s) for h in shells.values())
            print(f"{name.split('/')[-1][:48]:48s} {d:6.3f}")
            break

# --- cubo del acople lado motor vs brida
print("\nVolumen A/B/brida:", [round(s.Volume()) for s in shells.values()])
