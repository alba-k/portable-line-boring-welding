# Version de la carcasa para el 1004 R00 (layout con el motor en +X): se ESPEJA respecto del plano del eje de la corona y se traslada
# para que el eje de la corona quede en el origen del 1004 R00 (corona en (0,0,17,35)). Uso: [BASE=1] python -I exportar_R00.py
import os, sys, json
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import carcasa_avance as C
XC = C.XC
def F(shape):
    s = shape.val().mirror("YZ", cq.Vector(XC, 0, 0))
    return s.moved(cq.Location(cq.Vector(-XC, -C.YC, 17.35 - C.ZW)))
AZUL = cq.Color(34/255, 113/255, 179/255); AL = cq.Color(190/255, 196/255, 203/255)
OUT = os.path.join(HERE, "para_1004_R00", "prisma"); os.makedirs(OUT, exist_ok=True)
items = [("211203-15-1022-R00--CarcasaAvance--ParteA", C.parte_a, AZUL), ("211203-15-1022-R00--CarcasaAvance--ParteB", C.parte_b, AZUL), ("211203-15-1011-R00--BridaMotorAvance", C.brida, AL)]
asm = cq.Assembly(name="CarcasaAvance--R00")
for n, s, c in items:
    sh = F(s); asm.add(cq.Workplane("XY").add(sh), name=n, color=c)
    a = cq.Assembly(name=n + "--raiz"); a.add(cq.Workplane("XY").add(sh), name=n, color=c); a.save(os.path.join(OUT, n + ".step"))
asm.save(os.path.join(OUT, "211203-15-1022-R00--CarcasaAvance--Presentacion.step"))
print("ok", OUT)

# manivela 1023 (misma transformacion): cubo+brazo acero oscuro, empunadura naranja
import manivela as M
body, knob = M.build()
n = "211203-15-1023-R00--ManivelaSinfinAvance"
a = cq.Assembly(name=n + "--raiz")
a.add(cq.Workplane("XY").add(F(body)), name=n + "--CuboBrazo", color=cq.Color(70/255, 72/255, 80/255))
a.add(cq.Workplane("XY").add(F(knob)), name=n + "--Empunadura", color=cq.Color(235/255, 110/255, 30/255))
a.save(os.path.join(OUT, n + ".step"))
print("manivela ok")
