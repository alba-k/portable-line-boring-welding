"""Seccion 9 en el estilo de las diapositivas (Ulrich): arbol horizontal con nodos circulares y
ramas tachadas; tabla de combinacion con columnas, cajas con sombra y lineas que unen fragmentos."""
import json

# arbol: lista de clases; cada clase = (nombre, ok_o_None, [hojas (nombre, ok)])
TREES = {
 1: ("Acoplar la pieza\ncon la máquina", [
      ("Unión mecánica", None, [("Brida de sujeción con pernos", 0), ("Cadena o correa de tensado", 0), ("Mandril hidráulico expansible", 0)]),
      ("Unión magnética", None, [("Base magnética de alta fuerza", 1)]),
      ("Unión adhesiva", None, [("Pegamento epóxico estructural", 0)]),
      ("Unión soldada", None, [("Fijación temporal por soldadura", 1)])]),
 2: ("Transformar y\ntransmitir energía", [
      ("Combustión", None, [("Motor de combustión con cadena", 0)]),
      ("Muscular", None, [("Pedales accionados por el operador", 0)]),
      ("Eléctrica con engranajes", None, [("Motorreductor eléctrico monofásico", 1), ("Servomotor con reductor planetario", 1), ("Motor paso a paso con tornillo sin fin", 0)]),
      ("Eléctrica con transmisión flexible", None, [("Motor AC con correa dentada", 1)])]),
 3: ("Sujetar la\nherramienta", [
      ("Sujeción por rozamiento", None, [("Portabrocas de tres mordazas", 0), ("Portapinzas de alta rigidez", 0)]),
      ("Unión elástica", None, [("Acoplamiento elástico de garras", 0)]),
      ("Bloqueo positivo (por forma)", None, [("Asiento transversal en la barra", 1), ("Cabezal de arrastre con chavetas", 1), ("Brida rígida con pernos axiales", 1)])]),
 4: ("Transportar material\npara soldadura", [
      ("Impulsión del alambre", None, [("Transporte neumático del alambre", 0), ("Alimentación manual del alambre", 0), ("Alimentador sobre la máquina", 1)]),
      ("Conducción de las líneas", None, [("Cable-manguera flexible (\\textit{conduit})", 1), ("Mangueras independientes con resorte", 0)]),
      ("Guiado del movimiento", None, [("Cadena portacables articulada", 1)])]),
 5: ("Controlar velocidad\ny alcance", [
      ("Control por el operador", None, [("Estimación visual del operador", 0), ("Comandos de voz sin retroalimentación", 0)]),
      ("Regulación dedicada", None, [("Finales de carrera y potenciómetro", 0), ("Variador de frecuencia (VFD)", 1)]),
      ("Control programable", None, [("PLC con HMI táctil", 1), ("Microcontrolador con encoder", 1)])]),
}

STYLE = r"""\tikzset{
  arbnodo/.style={circle, draw, line width=0.6pt, fill=white, minimum size=3.2mm, inner sep=0pt},
  arbrama/.style={line width=0.5pt},
  arbtacha/.style={line width=1pt},
  combcaja/.style={draw, line width=0.7pt, fill=white, text width=2.6cm, align=center, minimum height=1.15cm,
                   font=\footnotesize, execute at begin node={\hyphenpenalty=10000},
                   double copy shadow={shadow xshift=1.2pt, shadow yshift=-1.2pt, fill=gray!45, draw=none}},
}"""

def tex(s):
    return s.replace("\n", "\\\\")

def tree(n):
    root, classes = TREES[n]
    dy = 0.62; gap = 0.75
    nleaf = sum(len(k) for _, _, k in classes)
    span = (nleaf - 1) * dy + (len(classes) - 1) * gap
    y0 = span / 2
    o = [r"\begin{tikzpicture}[font=\small]",
         r"  \node[arbnodo] (R) at (0,0) {};",
         r"  \node[anchor=east, align=right, font=\small\bfseries] at (R.west) {%s};" % tex(root)]
    labels = []
    idx = 0
    for ci, (cname, _, kids) in enumerate(classes):
        ys = [y0 - (idx + j) * dy - ci * gap for j in range(len(kids))]
        cy = sum(ys) / len(ys)
        allbad = all(ok == 0 for _, ok in kids)
        o.append(r"  \node[arbnodo] (C%d) at (4.2,%.3f) {};" % (ci, cy))
        o.append(r"  \draw[arbrama] (R) -- (C%d);" % ci)
        labels.append(r"  \node[anchor=south, font=\footnotesize\itshape, inner sep=1pt, fill=white] at ([yshift=0.5mm]C%d.north) {%s};" % (ci, cname))
        if allbad:
            o.append(r"  \draw[arbtacha] ($(R)!0.45!(C%d)+(-0.12,-0.2)$) -- ++(0.24,0.4);" % ci)
        for j, (lname, ok) in enumerate(kids):
            ly = ys[j]
            o.append(r"  \node[arbnodo] (L%d_%d) at (8.0,%.3f) {};" % (ci, j, ly))
            o.append(r"  \draw[arbrama] (C%d) -- (L%d_%d);" % (ci, ci, j))
            o.append(r"  \node[anchor=west, font=\footnotesize] at (L%d_%d.east) {%s};" % (ci, j, lname))
            if not ok and not allbad:
                o.append(r"  \draw[arbtacha] ($(C%d)!0.7!(L%d_%d)+(-0.12,-0.2)$) -- ++(0.24,0.4);" % (ci, ci, j))
        idx += len(kids)
    o += labels
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)

LEGEND = (r"\par\smallskip{\footnotesize \tikz[baseline=-0.6ex]{\draw[line width=0.5pt] (0,0) -- (0.9,0); "
          r"\draw[line width=1pt] (0.33,-0.18) -- ++(0.24,0.36);} rama tachada: alternativa descartada}")

COLS = [("Acoplar\\\\la pieza", ["Base magnética de alta fuerza", "Fijación temporal por soldadura"]),
        ("Transformar y\\\\transmitir energía", ["Motorreductor monofásico", "Motor AC con correa dentada", "Servomotor con reductor planetario"]),
        ("Sujetar la\\\\herramienta", ["Asiento transversal en la barra", "Cabezal de arrastre con chavetas", "Brida rígida con pernos axiales"]),
        ("Transportar material\\\\de soldadura", ["Cable-manguera (\\textit{conduit})", "Alimentador sobre la máquina", "Cadena portacables"]),
        ("Controlar velocidad\\\\y alcance", ["PLC con HMI táctil", "Variador de frecuencia (VFD)", "Microcontrolador con encoder"])]
CONCEPTS = [("Concepto A", "line width=0.7pt", [1, 0, 2, 0, 1], 0.32),
            ("Concepto B", "line width=0.7pt, dashed", [0, 1, 0, 2, 2], 0.16),
            ("Concepto C", "line width=0.9pt, densely dotted", [0, 2, 1, 1, 0], 0.0),
            ("Concepto D", "line width=0.7pt, dash dot", [1, 1, 0, 0, 0], -0.16)]

def combo():
    X = [0, 3.9, 7.8, 11.7, 15.6]; Y = [0, -1.75, -3.5]
    o = [r"\resizebox{\textwidth}{!}{%", r"\begin{tikzpicture}"]
    for c, (h, opts) in enumerate(COLS):
        o.append(r"  \node[align=center, font=\small\bfseries, text width=3.4cm, execute at begin node={\hyphenpenalty=10000}] at (%.2f,1.65) {%s};" % (X[c], h))
        for r, t in enumerate(opts):
            o.append(r"  \node[combcaja] (c%dr%d) at (%.2f,%.2f) {%s};" % (c, r, X[c], Y[r], t))
    o.append(r"  \draw[line width=0.6pt] (-1.75,0.8) -- (17.35,0.8);")
    for c in range(4):
        xm = (X[c] + X[c + 1]) / 2
        o.append(r"  \draw[line width=0.6pt] (%.2f,2.5) -- (%.2f,-4.3);" % (xm, xm))
    for (lab, st, path, dy) in CONCEPTS:
        for c in range(4):
            a, b = path[c], path[c + 1]
            o.append(r"  \draw[%s] ([yshift=%.2fcm]c%dr%d.east) -- ([yshift=%.2fcm]c%dr%d.west);" % (st, dy, c, a, dy, c + 1, b))
    o.append(r"  \node[font=\small\itshape] at (7.8,-4.8) {Combinaciones teóricas: $2 \times 3 \times 3 \times 3 \times 3 = 162$};")
    for i, (lab, st, _, _) in enumerate(CONCEPTS):
        x = 1.6 + i * 3.6
        o.append(r"  \draw[%s] (%.2f,-5.5) -- ++(1.0,0) node[right, font=\small] {%s};" % (st, x, lab))
    o.append(r"\end{tikzpicture}}")
    return "\n".join(o)

if __name__ == "__main__":
    json.dump({"style": STYLE, "trees": {n: tree(n) for n in TREES}, "legend": LEGEND, "combo": combo()},
              open("/home/claude/gen9b.json", "w", encoding="utf-8"), ensure_ascii=False)
    print("ok")
