# Carcasa partida de la unidad de giro (211203-15-1005 R00) + base/pedestal/cuna del motor (211203-15-1025 R01)
# Parametrica: lee 211203-15-1005-R00--CuerpoUnidadDeGiro--Variables.txt (formato de ecuaciones de SolidWorks).
# Marco de la PIEZA (mm): origen = centro de la corona; Y = eje de la corona; X = eje del sinfin (motor hacia -X); Z hacia el sinfin.
#   plano de junta de las mitades = Y = 0 (contiene el eje del sinfin y es el plano medio de la corona)
# Marco del ENSAMBLE 211203-30-1001 (medido): Xg = Y ; Yg = YG_CUE_Corona - Z ; Zg = ZG_CUE_Filete - X   (a_global())
import math, os, re
import cadquery as cq

V = cq.Vector
HERE = os.path.dirname(os.path.abspath(__file__))
VARS_FILE = os.environ.get("VARS_1005", os.path.join(HERE, "211203-15-1005-R00--CuerpoUnidadDeGiro--Variables.txt"))


def load_vars(path):
    """lee un txt de ecuaciones de SolidWorks: "NOMBRE" = expresion 'comentario"""
    env = {"pi": math.pi, "cos": lambda a: math.cos(math.radians(a)), "sin": lambda a: math.sin(math.radians(a))}
    for ln in open(path, encoding="utf-8"):
        ln = ln.strip()
        if not ln or ln.startswith("'"):
            continue
        m = re.match(r'^"([^"]+)"\s*=\s*(.+)$', ln)
        if not m:
            continue
        name, rhs = m.group(1), m.group(2)
        rhs = re.sub(r"'.*$", "", rhs).strip()                     # quita el comentario
        rhs = re.sub(r'"([^"]+)"', r"\1", rhs)                       # "A" -> A
        env[name] = eval(rhs, {"__builtins__": {}}, env)
    return env


P = load_vars(VARS_FILE)
g = lambda k: P[k]

A_SIN_COR = g("A_SIN_COR"); D_COR_EXT = g("D_COR_Ext"); D_SIN_EXT = g("D_SIN_Ext"); B_COR = g("B_COR")
D_ROD_EXT, T_ROD, C_ROD = g("D_ROD_Ext"), g("T_ROD"), g("C_ROD")
D_ROD_SIN_EXT, T_ROD_SIN, C_ROD_SIN = g("D_ROD_SIN_Ext"), g("T_ROD_SIN"), g("C_ROD_SIN")
L_SIN_ROSCA, L_SIN_LIBRE, D_SIN_HOMBRO = g("L_SIN_Rosca"), g("L_SIN_Libre"), g("D_SIN_Hombro")
L_EJH_RETEN, L_EJH_COLLAR, L_SEP = g("L_EJH_Reten"), g("L_EJH_Collar"), g("L_SEP")
L_EJH_TRAMOROD, L_EJH_TRAMOCOR, L_EJH_TOTAL = g("L_EJH_TramoRod"), g("L_EJH_TramoCor"), g("L_EJH_Total")
L_TAP_ESPIGA, T_LAI, L_TAP_SIN_ESPIGA, T_TAP_SIN_BRIDA = g("L_TAP_Espiga"), g("T_LAI"), g("L_TAP_SIN_Espiga"), g("T_TAP_SIN_Brida")
D_TAP_CIRC, D_TAP_SIN_CIRC = g("D_TAP_CircTorn"), g("D_TAP_SIN_CircTorn")
D_EJH_COLLAR, D_EJH_ASIENTO_COR, D_EJH_ROD_INT = 84.0, 75.0, g("T_ROD") * 0 + 70.0
D_TAP, T_TAP = 150.0, 14.0
SG = g("SIGNO_COLLAR")                       # +1: collar hacia +Y (lado de la mitad B)
Y_EJE_DESP = -SG * g("E_CUE_Eje")              # centro del eje hueco respecto de la corona (= -2)
X_CARA, X_COPA_DEL, X_COPA_INT, X_TUNEL = g("X_CUE_Cara"), g("X_CUE_CopaDel"), g("X_CUE_CopaInt"), g("X_CUE_Tunel")
T_PLACA = g("T_CUE_Placa")
Y_CARA_N, Y_CARA_P = -g("L_CUE_Mitad"), g("L_CUE_MitadB")          # la mitad A esta en Y<0 y la B en Y>0
Y_COPA_DEL_N, Y_COPA_DEL_P = -g("P_CUE_CopaDelA"), g("P_CUE_CopaDelB")
Y_COPA_INT_N, Y_COPA_INT_P = -g("O_CUE_Asiento"), g("P_CUE_CopaIntB")
Y_CAV_N, Y_CAV_P = -g("H_CUE_Cavidad"), g("H_CUE_CavidadB")
R_CAV_COR, R_PLACA, R_TUNEL_SIN, R_PLACA_SIN = g("R_CUE_CavCor"), g("R_CUE_Placa"), g("R_CUE_Tunel"), g("R_CUE_PlacaSin")
R_ASIENTO_SIN = D_ROD_SIN_EXT / 2
Z_SIN = g("Z_CUE_Sinfin")
Z_APOYO, Z_SUP = g("Z_CUE_Apoyo"), -g("H_CUE_Sup")            # apoyo (lado sinfin) = +150 ; superior (lado corona) = -108
R_ESQ_APOYO, R_ESQ_SUP = g("R_CUE_EsqApoyo"), g("R_CUE_EsqSup")
R_BOSS, L_BOSS = g("R_CUE_Disco"), g("L_CUE_Disco")
D_M6_CIRC, A_M6 = g("D_CUE_CircM6"), g("A_CUE_M6")
ZG_FILETE, YG_CORONA = g("ZG_CUE_Filete"), g("YG_CUE_Corona")
TAP = dict(m5=4.2, m6=5.0, m8=6.8, m12=10.5)

SPLIT_BOLTS = [(g(f"XB_CUE_P{k}") - X_CARA, Z_APOYO - g(f"ZB_CUE_P{k}")) for k in range(1, 10)]   # desde los bordes (positivas)
PINS = [(g(f"XB_CUE_G{k}") - X_CARA, Z_APOYO - g(f"ZB_CUE_G{k}")) for k in (1, 2)]
TOP_M5 = [(sx * g("X_CUE_TopM5"), y) for y in (-g("Y_CUE_TopM5A"), g("Y_CUE_TopM5B")) for sx in (-1, 1)]   # PROVISIONAL
FOOT_M8 = [(sx * g("X_CUE_PieM8"), y) for y in (-g("Y_CUE_PieM8A"), g("Y_CUE_PieM8B")) for sx in (-1, 1)]
PLUG_DRAIN = (20, 12)           # (x, y) en la cara de apoyo, hacia el tunel
PLUG_FILL_YZ = (12, 60)         # (y, z) en la cara +X: llenado y nivel (se llena hasta rebosar)


# ------------------------------------------------------------------ utilidades
def cyl(r, p0, d, h):
    return cq.Workplane().add(cq.Solid.makeCylinder(r, h, V(*p0), V(*d)))


def cone(r_big, r_small, p0, d, h):
    return cq.Workplane().add(cq.Solid.makeCone(r_big, r_small, h, V(*p0), V(*d)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane().box(x1 - x0, y1 - y0, z1 - z0).translate(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))


class _EdgesYAtZ(cq.Selector):
    def __init__(self, zc):
        self.zc = zc

    def filter(self, objs):
        out = []
        for e in objs:
            bb = e.BoundingBox()
            if abs(bb.ylen - (Y_CARA_P - Y_CARA_N)) < 1e-3 and abs(e.Center().z - self.zc) < 1e-3:
                out.append(e)
        return out


def rigid(shape, R, T):
    """movimiento rigido p -> R p + T (R: matriz 3x3 por filas, rotacion propia); eje-angulo + traslacion"""
    import numpy as np
    R = np.array(R, float)
    ang = math.degrees(math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2))))
    if ang < 1e-9:
        return shape.translate(V(*T))
    if abs(ang - 180) < 1e-6:
        w, vv = np.linalg.eigh((R + np.eye(3)) / 2)
        axis = vv[:, -1]
    else:
        axis = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
        axis = axis / np.linalg.norm(axis)
    return shape.rotate(V(0, 0, 0), V(*axis), ang).translate(V(*T))


def a_global(shape):
    """pieza -> ensamble 1001:  Xg = Y ; Yg = YG - Z ; Zg = ZG - X"""
    return rigid(shape, [[0, 1, 0], [0, 0, -1], [-1, 0, 0]], (0, YG_CORONA, ZG_FILETE))


# ------------------------------------------------------------------ cuerpo exterior
def build_body():
    body = box(-X_CARA, X_CARA, Y_CARA_N, Y_CARA_P, Z_SUP, Z_APOYO)
    body = body.edges(_EdgesYAtZ(Z_SUP)).fillet(R_ESQ_SUP)
    body = body.edges(_EdgesYAtZ(Z_APOYO)).fillet(R_ESQ_APOYO)
    body = body.faces("<Y or >Y").chamfer(1.0)
    body = body.union(cyl(R_BOSS, (-X_CARA, 0, Z_SIN), (1, 0, 0), L_BOSS))
    return body


def build_cuts(body):
    # cavidad de la corona, placas-hombro y asientos de las copas 32014X
    body = body.cut(cyl(R_CAV_COR, (0, Y_CAV_N, 0), (0, 1, 0), Y_CAV_P - Y_CAV_N))
    body = body.cut(cyl(R_PLACA, (0, Y_COPA_INT_N - 0.5, 0), (0, 1, 0), Y_COPA_INT_P - Y_COPA_INT_N + 1.0))
    body = body.cut(cyl(D_ROD_EXT / 2, (0, Y_CARA_N - 1, 0), (0, 1, 0), Y_COPA_INT_N - Y_CARA_N + 1))
    body = body.cut(cyl(D_ROD_EXT / 2, (0, Y_COPA_INT_P, 0), (0, 1, 0), Y_CARA_P - Y_COPA_INT_P + 1))
    body = body.cut(cone(D_ROD_EXT / 2 + 1, D_ROD_EXT / 2, (0, Y_CARA_N, 0), (0, 1, 0), 1.0))
    body = body.cut(cone(D_ROD_EXT / 2 + 1, D_ROD_EXT / 2, (0, Y_CARA_P, 0), (0, -1, 0), 1.0))
    # tunel del sinfin, placas-hombro y asientos de las copas 30205
    body = body.cut(cyl(R_TUNEL_SIN, (-X_TUNEL, 0, Z_SIN), (1, 0, 0), 2 * X_TUNEL))
    body = body.cut(cyl(R_PLACA_SIN, (-X_COPA_INT - 0.5, 0, Z_SIN), (1, 0, 0), 2 * X_COPA_INT + 1))
    body = body.cut(cyl(R_ASIENTO_SIN, (X_COPA_INT, 0, Z_SIN), (1, 0, 0), X_CARA - X_COPA_INT + 1))
    body = body.cut(cyl(R_ASIENTO_SIN, (-X_CARA - 1, 0, Z_SIN), (1, 0, 0), X_CARA - X_COPA_INT + 1))
    body = body.cut(cone(R_ASIENTO_SIN + 1, R_ASIENTO_SIN, (X_CARA, 0, Z_SIN), (-1, 0, 0), 1.0))
    body = body.cut(cone(R_ASIENTO_SIN + 1, R_ASIENTO_SIN, (-X_CARA, 0, Z_SIN), (1, 0, 0), 1.0))
    # 6 M5 de las tapas 1004 (D132) en ambas caras Y
    for k in range(6):
        a = math.radians(60 * k)
        x, z = D_TAP_CIRC / 2 * math.cos(a), D_TAP_CIRC / 2 * math.sin(a)
        body = body.cut(cyl(TAP['m5'] / 2, (x, Y_CARA_N - 1, z), (0, 1, 0), 13))
        body = body.cut(cyl(TAP['m5'] / 2, (x, Y_CARA_P + 1, z), (0, -1, 0), 13))
    # 4 M5 de las tapas 1012 / 1013 (D72 a 45 grados)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        y, z = D_TAP_SIN_CIRC / 2 * math.cos(a), Z_SIN + D_TAP_SIN_CIRC / 2 * math.sin(a)
        body = body.cut(cyl(TAP['m5'] / 2, (X_CARA + 1, y, z), (-1, 0, 0), 13))
        body = body.cut(cyl(TAP['m5'] / 2, (-X_CARA - 1, y, z), (1, 0, 0), 13))
    # cara de la linterna: 4 M6 en D140, centrados en el eje del sinfin
    for k in range(4):
        a = math.radians(A_M6 + 90 * k)
        y, z = D_M6_CIRC / 2 * math.cos(a), Z_SIN + D_M6_CIRC / 2 * math.sin(a)
        body = body.cut(cyl(TAP['m6'] / 2, (-X_CARA - 1, y, z), (1, 0, 0), 15))
    return body


def build_joint_features(body):
    for x, z in SPLIT_BOLTS:
        body = body.cut(cyl(3.3, (x, 0, z), (0, 1, 0), Y_CARA_P + 1))
        body = body.cut(cyl(5.5, (x, Y_CARA_P - 6.5, z), (0, 1, 0), 8))
        body = body.cut(cyl(TAP['m6'] / 2, (x, 0, z), (0, -1, 0), 14))
    for x, z in PINS:
        body = body.cut(cyl(3.0, (x, -10, z), (0, 1, 0), 20))
    for x, y in TOP_M5:                                                    # cara superior (lado corona): caja del avance
        body = body.cut(cyl(TAP['m5'] / 2, (x, y, Z_SUP - 1), (0, 0, 1), 9))
    for x, y in FOOT_M8:                                                   # cara de apoyo (lado sinfin): base
        body = body.cut(cyl(TAP['m8'] / 2, (x, y, Z_APOYO + 1), (0, 0, -1), 15))
    # tapon de vaciado: en el punto mas bajo (cara de apoyo -> tunel del sinfin)
    body = body.cut(cyl(TAP['m12'] / 2, (PLUG_DRAIN[0], PLUG_DRAIN[1], Z_APOYO + 1), (0, 0, -1), 26))
    # tapon de llenado/nivel en la cara +X
    body = body.cut(cyl(TAP['m12'] / 2, (X_CARA + 1, PLUG_FILL_YZ[0], PLUG_FILL_YZ[1]), (-1, 0, 0), 36))
    return body


def build_halves():
    body = build_joint_features(build_cuts(build_body()))
    half_a = body.intersect(box(-300, 300, -300, 0, -300, 300))
    half_b = body.intersect(box(-300, 300, 0, 300, -300, 300))
    return body, half_a, half_b


# ------------------------------------------------------------------ base 1025: placa + pedestal bajo la carcasa + 2 cunas del motor
# Se construye directamente en el marco del ENSAMBLE (Xg, Yg, Zg). Supuesto: +Yg es "arriba" (el sinfin queda debajo de la corona).
T_BASE = 12.0
Y_PLACA_TOP = -110.0                       # cara superior de la placa
Z_CUNAS = (ZG_FILETE + 320.0, ZG_FILETE + 410.0)     # bajo el cuerpo del motor (zg = 429,25 y 519,25)


def build_base():
    yb = Y_PLACA_TOP
    x_half = 115.0
    z0, z1 = ZG_FILETE - (X_CARA + 25.0), ZG_FILETE + 470.0
    plate = box(-x_half, x_half, yb - T_BASE, yb, z0, z1)
    # pedestal: dos muros bajo las filas de M8 de la carcasa (Xg = Y_pieza)
    y_apoyo = YG_CORONA - Z_APOYO                              # -50: cara de apoyo de la carcasa
    for xr in (-g("Y_CUE_PieM8A"), g("Y_CUE_PieM8B")):
        plate = plate.union(box(xr - 10, xr + 10, yb, y_apoyo, ZG_FILETE - X_CARA, ZG_FILETE + X_CARA - L_BOSS - 0.5))   # no toca el disco D160
    # cunas del motor: placas de 12 mm con corte R101 centrado en el eje del sinfin (Xg=0, Yg=0)
    for zc in Z_CUNAS:
        s = box(-100, 100, yb, 0, zc - 6, zc + 6)
        s = s.cut(cyl(101.0, (0, 0, zc - 7), (0, 0, 1), 14))
        plate = plate.union(s)
    # taladros: 4 M8 de la carcasa (D9 pasante por muro y placa)
    for xl, yl in FOOT_M8:
        xg, zg = yl, ZG_FILETE - xl
        plate = plate.cut(cyl(4.5, (xg, y_apoyo + 1, zg), (0, -1, 0), (y_apoyo - (yb - T_BASE)) + 2))
    # acceso al tapon de vaciado (D30) y 4 taladros de fijacion a la maquina (D11, provisional)
    plate = plate.cut(cyl(15.0, (PLUG_DRAIN[1], yb + 1, ZG_FILETE - PLUG_DRAIN[0]), (0, -1, 0), T_BASE + 2))
    for xg, zg in [(-95, z0 + 15), (95, z0 + 15), (-95, z1 - 15), (95, z1 - 15)]:
        plate = plate.cut(cyl(5.5, (xg, yb + 1, zg), (0, -1, 0), T_BASE + 2))
    return plate


if __name__ == "__main__":
    body, A, B = build_halves()
    for n, s in (("A", A), ("B", B)):
        v = s.val()
        print("mitad", n, "volumen cm3", round(v.Volume() / 1e3, 1), "solidos", len(v.Solids()), "valido", v.isValid())
    print("masa Al 6061:", round((A.val().Volume() + B.val().Volume()) * 2.70e-6, 2), "kg")
    base = build_base()
    print("base: volumen cm3", round(base.val().Volume() / 1e3, 1), "valido", base.val().isValid())
    print("Y_CARA_N/P", Y_CARA_N, Y_CARA_P, "cavidad", Y_CAV_N, Y_CAV_P, "copa int", Y_COPA_INT_N, Y_COPA_INT_P, "X_CARA", X_CARA, "X_COPA_INT", X_COPA_INT)
