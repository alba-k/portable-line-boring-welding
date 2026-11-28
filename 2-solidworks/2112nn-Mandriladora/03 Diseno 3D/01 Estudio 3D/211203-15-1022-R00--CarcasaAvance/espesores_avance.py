# Espesor local de pared por trazado de rayos: desde puntos de las caras, un rayo hacia el interior del material; la longitud que queda
# dentro del solido hasta salir es el espesor en esa direccion. Muestra aleatoria con semilla fija.
import os, sys, random
import cadquery as cq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import carcasa_avance as C

random.seed(7)
def espesores(shape, n=7000, skip_planar_junta=True):
    out = []
    faces = shape.Faces()
    areas = [f.Area() for f in faces]
    for _ in range(n):
        f = random.choices(faces, weights=areas)[0]
        u = random.random(); v = random.random()
        try:
            p = f.positionAt(u, v)
            if f.distance(cq.Vertex.makeVertex(p.x, p.y, p.z)) > 1e-4:   # punto del dominio parametrico fuera de la cara recortada
                continue
            nrm = f.normalAt(p)
        except Exception as ex:
            continue
        d = cq.Vector(-nrm.x, -nrm.y, -nrm.z)
        if skip_planar_junta and abs(nrm.z) > 0.999 and abs(p.z - C.ZW) < 1e-3:
            continue                                   # cara del plano de junta: el rayo atraviesa todo el semi-cuerpo
        p0 = p + d * 1e-3
        e = cq.Edge.makeLine(p0, p0 + d * 40)
        try:
            seg = shape.intersect(e)
            L = sum(ed.Length() for ed in seg.Edges()) + 1e-3
        except Exception:
            continue
        if L > 0.01:
            out.append((L, (round(p.x, 1), round(p.y, 1), round(p.z, 1))))
    return out

for nombre, wp in (("Parte A", C.parte_a), ("Parte B", C.parte_b)):
    r = sorted(espesores(wp.val()))
    print(nombre, "muestras", len(r), "| min %.2f mm" % r[0][0], "| P5 %.2f" % r[int(len(r) * 0.05)][0], "| mediana %.2f" % r[len(r) // 2][0])
    for L, pt in r[:8]:
        print("   %.2f mm en" % L, pt)
