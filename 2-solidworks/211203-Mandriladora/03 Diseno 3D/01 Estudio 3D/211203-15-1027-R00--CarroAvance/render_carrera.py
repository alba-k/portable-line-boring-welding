# Imagen: posicion INICIAL (carro al final del husillo) y FINAL (carrera 150 mm hacia la carcasa).
import os, sys
import cadquery as cq
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import carro_avance as K
import render_carro as R
CARRERA = 150.0
X_FIN = 170.0
def conjunto(x0, tint):
    K.X0 = x0
    k = K.build(35); yt, ZB = k["yt"], K.ZB
    nut = cq.importers.importStep(R.TUE).val().transformGeometry(cq.Matrix([[0, 0, -1, x0 + K.T_CAR + 12], [0, 1, 0, yt], [1, 0, 0, ZB]]))
    cols = dict(carro=(34, 113, 179), axial=(30, 165, 150), collar1=(70, 70, 78), collar2=(70, 70, 78))
    mix = lambda c: tuple(int(v * (1 - tint) + 235 * tint) for v in c)
    out = [(k[n].val(), mix(c)) for n, c in cols.items()] + [(nut, mix((196, 120, 50)))]
    return out, yt
fin, yt = conjunto(X_FIN, 0.0)
ini, _ = conjunto(X_FIN + CARRERA, 0.55)
K.X0 = X_FIN
ZB, YB = K.ZB, K.YB
giro = cq.importers.importStep(R.GIRO).val()
hus = cq.importers.importStep(R.HUS).val().transformGeometry(cq.Matrix([[0, 0, 1, 110], [0, 1, 0, yt], [-1, 0, 0, ZB]]))   # husillo de 400 desde x=110 (SUPUESTO: apoyado en la carcasa del avance, lado giro)
barra = K.cylx(YB, ZB, 17.5, -85, X_FIN + CARRERA + K.T_CAR + 110).val()
items = [(giro, (120, 130, 150)), (barra, (222, 172, 60)), (hus, (185, 190, 200))] + fin + ini
meshes = [(R.tris(p, 0.6), c) for p, c in items]
im, pj = R.render([m for m in meshes if len(m[0])], (-0.30, -0.35, -1.0) if False else (-0.55, -0.45, -0.70), W=1400, H=800)
dr = ImageDraw.Draw(im)
R.label(im, pj, [("1 Carcasa del giro", (0, 180, ZB), (-20, 40)),
                 ("2 Barra (la empuja el carro)", (60, YB, ZB), (-60, 190)),
                 ("3 FINAL: carro junto a la carcasa", (X_FIN + 15, yt + 30, ZB), (-560, -60)),
                 ("4 INICIO: carro al final del husillo", (X_FIN + CARRERA + 15, yt + 30, ZB), (100, -110)),
                 ("5 Husillo Tr16x4 (400)", (300, yt + 8, ZB), (-90, 220)),
                 ("6 Tuerca", (X_FIN + 52, yt + 10, ZB), (-130, -120))])
dr = ImageDraw.Draw(im)
dr.text((20, 14), "Carrera 150 mm: del INICIO (claro) al FINAL (oscuro)", font=ImageFont.truetype("arialbd.ttf", 34), fill=(10, 10, 10))
dr.text((20, 762), "Distancias supuestas, salvo los 200 mm entre ejes (dato de Mauri)", font=ImageFont.truetype("arialbd.ttf", 26), fill=(60, 60, 60))
im.save(os.path.join(HERE, "211203-15-1027-R00--CarroAvance--carrera.png")); print("ok")
