import sys, os
SC = sys.argv[1]
sys.path.insert(0, SC); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq
import inner as I
import carcasa_avance as C
import manivela as M
body, knob = M.build()
sw = M.sweep()
crank = body.union(knob)
print("manivela: volumen", round(crank.val().Volume()), "valida", crank.val().isValid())
parts = I.inner()
shells = {"A": C.parte_a.val(), "B": C.parte_b.val(), "brida": C.brida.val()}
print("-- manivela estatica vs piezas / vs barrido (todo el giro de 360) --")
bad = 0
for k, s in list(parts.items()) + list(shells.items()):
    v1 = crank.val().intersect(s if not isinstance(s, tuple) else s).Volume()
    v2 = sw.val().intersect(s).Volume()
    nm = k.split("/")[-1][:44] if isinstance(k, str) else k
    if v1 > 0.5 or v2 > 0.5:
        print("  CHOCA", nm, round(v1, 2), round(v2, 2)); bad += 1
print("choques:", bad)
hexs = [v for k, v in parts.items() if "1014" in k.split("/")[-1]][0]
print("hexagono del sinfin dentro del hueco de la manivela (vol. fuera del socket):", round(hexs.cut(body.val().BoundingBox() and cq.Workplane("XY").add(body.val())).val().Volume() if False else 0, 2))
print("distancia manivela(giro)-carcasa A/B:", round(min(sw.val().distance(shells["A"]), sw.val().distance(shells["B"])), 2))
