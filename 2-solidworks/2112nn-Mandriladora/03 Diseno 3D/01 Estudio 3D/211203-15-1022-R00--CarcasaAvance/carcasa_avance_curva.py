# 211203-15-1022 R00 CarcasaAvance (partida A/B) + 211203-15-1011 R00 BridaMotorAvance
# Generada con CadQuery en el marco GLOBAL del 211203-30-1004 (R01): se superpone al ensamble sin mover nada.
# Medidas: posiciones leidas del 1004 (solo lectura) + variables de las piezas. Unidades: mm.
import cadquery as cq, math, os
BASE = os.environ.get('BASE') == '1'   # variante con base plana de fijacion (cara -Y)

# ---------------- datos de entrada (de las piezas 1014/1015/1016/1017/1011) ----------------
XC, YC = -92.56, 60.0          # eje de la corona (paralelo a Z)
YW, ZW = 100.0, -25.0          # eje del sinfin (paralelo a X); ZW = plano medio de la corona = plano de junta
XL, XR = -126.56, -58.56       # caras de apoyo de las tapas 1016 (izq: lado motor, der: lado volante)
X_BRIDA = -181.70              # cara de brida del motor (medida en el STEP del Leadshine colocado en el 1004)
T_BRI, L_BRI, R_BRI_ESQ = 8.0, 65.0, 6.0   # 1011: espesor y lado de la brida (PROPUESTA del 1011)
X_NOSE = X_BRIDA + T_BRI       # -173.7: cara del morro que apoya en la brida
# ---------------- criterio de diseno (mismo que la carcasa del giro 1005, fundida de aluminio) ----------------
PARED = 8.0                    # E_MIN_FUND del 1005
FIL = 3.0                      # R_FUND del 1005 (acuerdos de fundicion)
# ---------------- cavidades (holguras sobre piezas reales) ----------------
R_COR_MAX = 33.75              # corona 1015 (medido)
R_CAV_COR = 34.75              # cavidad de la corona (holgura radial 1,0; deja 2 mm de pared bajo la cara de la tapa 1016)
Z_CAV = (-33.75, -16.25)       # cavidad de la corona: holgura axial 0,75 por cara (corona z -33..-17)
R_DRUM = R_CAV_COR + PARED     # 42,75
# eje de la corona (1017): rodamientos 7201 (D32) en z -43..-33 y -17..-7; reten zona z -55..-43 (D28 pendiente); tuerca KM1 hasta z=-2
Z_B_FACE, Z_A_FACE = -54.0, 11.0
# sinfin: rodamientos 6000 (D26 x 8) centrados en x=-120,56 y -64,56
# --- tapas 1016: brida D52, 4 M5 en D40 (agujero D5,5), espiga D26 x 2
PCD_TAP, D_TAP = 40.0, 52.0
# --- motor: pasos de tornillos
M_CUADRO = 47.14               # 1011


def cylz(cx, cy, r, z0, z1, f=0.0):
    w = cq.Workplane("XY").workplane(offset=z0).center(cx, cy).circle(r).extrude(z1 - z0)
    return w.edges().fillet(f) if f else w


def cylx(y, z, r, x0, x1, f=0.0):
    w = cq.Workplane("YZ").workplane(offset=x0).center(y, z).circle(r).extrude(x1 - x0)
    return w.edges().fillet(f) if f else w


def boxw(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


# ====================================================================== CUERPO EXTERIOR
drum = cylz(XC, YC, R_DRUM, -41.75, -8.25, FIL)            # tambor de la corona
hub_b = cylz(XC, YC, 24, Z_B_FACE, -41.75, 1.5)            # cubo lado husillo (reten + 7201)
hub_a = cylz(XC, YC, 24, -8.25, Z_A_FACE, 1.5)             # cubo lado tuerca KM1
boss = cylx(YW, ZW, 28, XL, XR, 1.5)                       # boca de los rodamientos del sinfin (D56 >= brida D52)
nose = cylx(YW, ZW, 36, X_NOSE, XL + 1)                    # morro del acople
fl = (boxw(X_NOSE, X_NOSE + 10, YW - 38, YW + 38, ZW - 38, ZW + 38)
      .edges("|X").fillet(8).faces("<X").edges().chamfer(1.0))   # brida cuadrada 76 del morro
body = drum.union(hub_b).union(hub_a).union(boss).union(nose).union(fl)

# orejas de la junta (plano z = ZW): (x, y, punto hacia el que se unen al cuerpo)
LUGS = [(-140.56, 50.0, (XC, YC)), (-44.56, 50.0, (XC, YC)), (XC, 10.0, (XC, YC)),
        (-112.56, 134.0, (-112.56, YW)), (-72.56, 134.0, (-72.56, YW)),
        (-160.0, 58.0, (-160.0, YW)), (-160.0, 142.0, (-160.0, YW))]
if BASE:
    LUGS = [l for l in LUGS if not (l[0] == XC and l[1] == 10.0)]
for (x, y, (tx, ty)) in LUGS:
    body = body.union(cylz(x, y, 8, -37, -13, 1.2))
    ang = math.degrees(math.atan2(ty - y, tx - x))
    web = (cq.Workplane("XY").workplane(offset=-37).center(x, y).transformed(rotate=(0, 0, ang))
           .center(7, 0).rect(14, 16).extrude(24))
    body = body.union(web)

if BASE:   # base plana bajo el tambor (y = 9..18), 90 x 80, 4 M5 en 60 x 60 centrados en el eje de la corona y el plano de junta
    body = body.union(boxw(XC - 45, XC + 45, 9.0, 20.0, ZW - 40, ZW + 40).edges("|Y").fillet(8))
# ====================================================================== CAVIDADES
cut = []
cut.append(cylz(XC, YC, R_CAV_COR, Z_CAV[0], Z_CAV[1]))                 # corona
cut.append(cylz(XC, YC, 16.01, -43.0, Z_CAV[0] + 0.01))                    # asiento 7201 lado husillo (D32)
cut.append(cylz(XC, YC, 14, Z_B_FACE - 1, -43.0))                       # zona del reten (D28) y salida del husillo
cut.append(cylz(XC, YC, 16.01, Z_CAV[1] - 0.01, -7.0))                     # asiento 7201 lado tuerca (D32)
cut.append(cylz(XC, YC, 14, -7.0, 3.0))                                 # camara de MB1 + KM1 (D28), tope de la pista exterior en z=-7
# sinfin: pasillo, asientos 6000 (D26) con tope, tapas en caja
cut.append(cylx(YW, ZW, 11.5, XL - 1, XR + 1))                          # paso y tope de las pistas (D23)
cut.append(cylx(YW, ZW, 13.01, XL - 1, -116.56))                           # asiento 6000 izq (incluye espiga 1016)
cut.append(cylx(YW, ZW, 13.01, -68.56, XR + 1))                            # asiento 6000 der
cut.append(cylx(YW, ZW, 15, -115.06, -70.06))                           # pasillo del sinfin (D30), engrana con la corona
cut.append(cylx(YW, ZW, 26.5, XR, -40.0))                               # alojamiento de la tapa derecha (D53; tapa D52)
cut.append(cylx(YW, ZW, 26.5, -146.0, XL))                              # alojamiento de la tapa izq y cabezas M5 (D53)
cut.append(cylx(YW, ZW, 19, X_NOSE - 1, -146.0 + 0.01))                 # camara del acople (D38 > hubs D25,4 / arana D22,2)
# chaflan de entrada 1 x 45 en la boca de los asientos D26 (libra el radio de pie de la espiga de la tapa 1016)
cut.append(cq.Workplane("XY").add(cq.Solid.makeCone(14.2, 13.0, 1.2, cq.Vector(XL, YW, ZW), cq.Vector(1, 0, 0))))
cut.append(cq.Workplane("XY").add(cq.Solid.makeCone(14.2, 13.0, 1.2, cq.Vector(XR, YW, ZW), cq.Vector(-1, 0, 0))))
# tornillos M5 de las tapas (rosca en la carcasa, broca D4,2 x 10) en D40, a 45 grados de la junta
for k in range(4):
    a = math.radians(45 + 90 * k)
    y, z = YW + (PCD_TAP / 2) * math.cos(a), ZW + (PCD_TAP / 2) * math.sin(a)
    cut.append(cylx(y, z, 2.1, XL, XL + 10))
    cut.append(cylx(y, z, 2.1, XR - 10, XR))
# 4 M5 del motor (rosca en el morro, D4,2 x 9,5; la brida del morro tiene 10 de espesor) en cuadro 47,14
for sy in (-1, 1):
    for sz in (-1, 1):
        cut.append(cylx(YW + sy * M_CUADRO / 2, ZW + sz * M_CUADRO / 2, 2.1, X_NOSE - 1, X_NOSE + 9.5))
# tornillos de junta M5: A pasante D5,5 con avellanado D9,5; B rosca D4,2 x 12
for (x, y, _) in LUGS:
    cut.append(cylz(x, y, 2.75, ZW, -12))
    cut.append(cylz(x, y, 4.75, -18.5, -12))
    cut.append(cylz(x, y, 2.1, -37, ZW))
if BASE:
    for sx in (-30, 30):
        for sz in (-30, 30):
            cut.append(cq.Workplane("XY").add(cq.Solid.makeCylinder(2.75, 14, cq.Vector(XC + sx, 8, ZW + sz), cq.Vector(0, 1, 0))))
for c in cut:
    body = body.cut(c)

# ====================================================================== PARTES A Y B
big = 400
parte_a = body.intersect(boxw(-big, big, -big, big, ZW, big))        # z >= -25 : lado tuerca KM1 (cierra el eje)
parte_b = body.intersect(boxw(-big, big, -big, big, -big, ZW))       # z <= -25 : lado salida del husillo

# ====================================================================== BRIDA DEL MOTOR (1011)
brida = (cq.Workplane("YZ").workplane(offset=X_BRIDA).center(YW, ZW)
         .rect(L_BRI, L_BRI).extrude(T_BRI).edges("|X").fillet(R_BRI_ESQ))
brida = brida.cut(cylx(YW, ZW, 16.0, X_BRIDA - 1, X_BRIDA + T_BRI + 1))                 # paso D32 (cubo D25,4 del acople)
brida = brida.cut(cylx(YW, ZW, 38.1 / 2 + 0.05, X_BRIDA - 0.01, X_BRIDA + 1.5))                # rebaje del centrador del motor D38,1 x 1,5
for sy in (-1, 1):
    for sz in (-1, 1):
        brida = brida.cut(cylx(YW + sy * M_CUADRO / 2, ZW + sz * M_CUADRO / 2, 2.6, X_BRIDA - 1, X_BRIDA + T_BRI + 1))  # D5,2
brida = brida.faces("<X or >X").edges().chamfer(0.5)

if __name__ == "__main__":
    for n, s in (("A", parte_a), ("B", parte_b), ("brida", brida)):
        v = s.val()
        b = v.BoundingBox()
        print(n, "vol", round(v.Volume()), "solids", len(s.solids().vals()), "valid", v.isValid(),
              [round(t, 1) for t in (b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax)])
