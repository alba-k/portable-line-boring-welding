# 211203-15-1023 R00 ManivelaSinfinAvance: manivela extraible para el hexagono de 8 mm (L12) del munon del sinfin 1014, lado volante.
# Marco GLOBAL del 1004 R01 (se espeja/traslada igual que la carcasa para el R00).
import os, sys, math
import cadquery as cq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carcasa_avance import cylx, boxw, YW, ZW
L_ARM = 60.0                                   # distancia eje - empunadura
X_HUB0, X_HUB1 = -42.4, -24.0                  # cubo: empieza tras el tramo redondo del munon (hexagono desde x=-42,56), 6 mm fuera de la tapa 1016
X_ARM0 = -30.0                                 # el brazo queda 2 mm fuera de las orejas de la carcasa (x<=-32): barre sin tocarlas
HEX_AF = 8.0                                   # hexagono del munon (D_SIN_Hex)
ANG_HEX = float(os.environ.get("ANG_HEX", "33.4"))
def build(ang=None):
    ang = ANG_HEX if ang is None else ang
    hub = cylx(YW, ZW, 10, X_HUB0, X_HUB1, 1.0)
    arm = boxw(X_ARM0, X_HUB1, YW - 10, YW + L_ARM + 7, ZW - 7, ZW + 7).edges("|X").fillet(6.5)
    body = hub.union(arm)
    hexd = (HEX_AF + 0.2) / math.cos(math.radians(30))          # D circunscrito con 0,1 de holgura por cara
    sock = (cq.Workplane("YZ").workplane(offset=X_HUB0 - 1).center(YW, ZW).transformed(rotate=(0, 0, ang))
            .polygon(6, hexd).extrude(14.5 + 1))               # prof. 14,5: cubre el hexagono (x -42,56..-30,56)
    body = body.cut(sock)
    body = body.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(1.25, 12, cq.Vector(-36.0, YW - 12, ZW), cq.Vector(0, 1, 0))))   # M3 prisionero (broca 2,5)
    knob = cylx(YW + L_ARM, ZW, 7, X_HUB1, 6.0, 2.0)
    return body, knob
def sweep():
    ring = cylx(YW, ZW, 67.0, X_ARM0, X_HUB1).union(cylx(YW, ZW, 67.0, X_HUB1, 6.0).cut(cylx(YW, ZW, 53.0, X_HUB1 - 1, 7.0)))
    return ring.union(cylx(YW, ZW, 10.0, X_HUB0, X_HUB1))
