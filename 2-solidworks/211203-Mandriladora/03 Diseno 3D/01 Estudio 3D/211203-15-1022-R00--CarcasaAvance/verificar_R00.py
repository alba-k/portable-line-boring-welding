import sys, os, json
SC = sys.argv[1]
sys.path.insert(0, SC); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq
import inner as I
I.R01 = json.load(open(SC + r"\r00.json"))
import exportar_R00 as E
C = E.C
parts = I.inner()
for k in list(parts):
    if "MotorPaso" in k:
        parts[k] = I.load("MotorPaso--CS-M22313WP--Leadshine.step").moved(cq.Location(cq.Vector(119.6, 28.45, -12.1)))
sh = {"A": E.F(C.parte_a), "B": E.F(C.parte_b), "brida": E.F(C.brida)}
bad = 0
for k, s in parts.items():
    row = []
    for n, h in sh.items():
        v = h.intersect(s).Volume(); row.append(f"{n}={v:.3f}")
        if v > 0.5: bad += 1
    print(k.split("/")[-1][:46].ljust(46), " ".join(row))
print("interferencias >0.5 mm3:", bad)
