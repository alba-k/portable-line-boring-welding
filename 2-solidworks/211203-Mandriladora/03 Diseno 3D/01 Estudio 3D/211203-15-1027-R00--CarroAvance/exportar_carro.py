# STEP con color del carro 1027 (config D35 y D50) y verificacion de interferencias contra barra, tuerca, husillo y carcasa del giro.
import os, sys
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import carro_avance as K
import render_carro as R
AZUL = cq.Color(34/255, 113/255, 179/255); VERDE = cq.Color(30/255, 165/255, 150/255); GRIS = cq.Color(70/255, 70/255, 78/255)
for d in (35, 50):
    k = K.build(d)
    n = f"211203-15-1027-R00--CarroAvance--D{d}"
    a = cq.Assembly(name=n + "--raiz")
    a.add(cq.Workplane("XY").add(k["carro"].val()), name=n + "--Carro", color=AZUL)
    a.add(cq.Workplane("XY").add(k["axial"].val()), name=n + "--Axial", color=VERDE)
    a.add(cq.Workplane("XY").add(k["collar1"].val()), name=n + "--CollarGiro", color=GRIS)
    a.add(cq.Workplane("XY").add(k["collar2"].val()), name=n + "--CollarExterior", color=GRIS)
    a.save(os.path.join(HERE, n + ".step"))
    # interferencias
    yt, ZB, YB = k["yt"], K.ZB, K.YB
    nut = cq.importers.importStep(R.TUE).val(); hus = cq.importers.importStep(R.HUS).val()
    xf = K.X0 + K.T_CAR + 12
    nut = nut.transformGeometry(cq.Matrix([[0, 0, -1, xf], [0, 1, 0, yt], [1, 0, 0, ZB]]))
    hus = hus.transformGeometry(cq.Matrix([[0, 0, 1, K.X0 - 30], [0, 1, 0, yt], [-1, 0, 0, ZB]]))
    barra = K.cylx(YB, ZB, d / 2, -85, K.X0 + K.T_CAR + 120).val()
    giro = cq.importers.importStep(R.GIRO).val()
    car = k["carro"].val()
    print(f"D{d}: volumen carro {car.Volume():.0f} mm3 (~{car.Volume()*2.7e-6:.2f} kg Al); alto {yt + 30 - (YB - (CFGH:=K.CFG[d]['rod'][2]/2+10)):.0f} mm")
    for nm, o in (("barra", barra), ("tuerca", nut), ("husillo", hus), ("carcasa giro", giro), ("axial", k["axial"].val()), ("collar1", k["collar1"].val()), ("collar2", k["collar2"].val())):
        print(f"   carro x {nm}: {car.intersect(o).Volume():.3f} mm3")
    for nm, o in (("barra", barra), ("tuerca", nut)):
        for pn in ("axial", "collar1", "collar2"):
            print(f"   {pn} x {nm}: {k[pn].val().intersect(o).Volume():.3f} mm3")
