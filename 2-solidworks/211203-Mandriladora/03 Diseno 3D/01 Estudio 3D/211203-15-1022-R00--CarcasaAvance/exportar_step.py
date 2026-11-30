# Exporta los STEP con COLOR (presentacion) de la carcasa del avance 1022 (partes A y B) y la brida 1011.
# Marco: global del 211203-30-1004 R01 (se superponen al ensamble sin mover nada).
import os, sys
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "prisma")
sys.path.insert(0, HERE)
import carcasa_avance as C

AZUL = cq.Color(34 / 255, 113 / 255, 179 / 255)       # RAL 5015 (carcasas, ESPECIFICACION-MODULOS sec. 4)
AL_NAT = cq.Color(190 / 255, 196 / 255, 203 / 255)     # aluminio natural / anodizado claro (brida)

N_A = "211203-15-1022-R00--CarcasaAvance--ParteA"
N_B = "211203-15-1022-R00--CarcasaAvance--ParteB"
N_BR = "211203-15-1011-R00--BridaMotorAvance"

items = [(N_A, C.parte_a, AZUL), (N_B, C.parte_b, AZUL), (N_BR, C.brida, AL_NAT)]

# conjunto (las 3 piezas, en posicion del 1004)
asm = cq.Assembly(name="CarcasaAvance--Presentacion")
for n, s, c in items:
    asm.add(s, name=n, color=c)
asm.save(os.path.join(OUT, "211203-15-1022-R00--CarcasaAvance--Presentacion.step"))

# una pieza por archivo (para entregar A y B por separado)
for n, s, c in items:
    a = cq.Assembly(name=n + "--raiz")
    a.add(s, name=n, color=c)
    a.save(os.path.join(OUT, n + ".step"))
print("STEP escritos en", HERE)
