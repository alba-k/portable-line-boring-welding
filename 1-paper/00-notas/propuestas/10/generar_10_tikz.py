# Genera esquemas TikZ (estilo croquis LaTeX, sin colores) de los modelos A, B, C, D y AD
L = []
def a(s): L.append(s)

def hatch(x0,y0,x1,y1):
    a(f"\\draw[line width=0.6pt] ({x0},{y0}) rectangle ({x1},{y1});")
    a(f"\\begin{{scope}}\\clip ({x0},{y0}) rectangle ({x1},{y1});")
    k = x0 - (y1-y0)
    while k < x1:
        a(f"\\draw[line width=0.25pt] ({k:.2f},{y0}) -- ({k+(y1-y0):.2f},{y1});")
        k += 0.18
    a("\\end{scope}")

def lab(tx,ty,px,py,text,anchor):
    a(f"\\draw[line width=0.3pt] ({px},{py}) -- ({tx},{ty}) node[anchor={anchor}, font=\\scriptsize, inner sep=1.5pt, align=center] {{{text}}};")

def model(acop, trans, suj, transp, ctrl):
    L.clear()
    a("\\begin{tikzpicture}[line cap=round, line join=round]")
    # orejas
    for x0,x1 in [(4.0,5.2),(8.8,10.0)]:
        hatch(x0,0.55,x1,1.7); hatch(x0,-1.7,x1,-0.55)
    lab(11.0,2.3,9.8,1.7,"Oreja (alojamiento\\\\desgastado)","south west")
    # barra
    a("\\draw[line width=0.7pt, fill=white] (1.6,-0.22) rectangle (11.3,0.22);")
    a("\\draw[line width=0.3pt, dash dot] (0.6,0) -- (14.2,0);")
    lab(6.0,-1.35,6.0,-0.22,"Barra","north")
    # colector
    a("\\draw[line width=0.6pt, fill=white] (1.0,-0.4) rectangle (1.6,0.4);")
    a("\\draw[line width=0.4pt] (1.3,-0.4) -- (1.3,0.4);")
    lab(1.9,1.2,1.3,0.4,"Colector\\\\rotativo","south west")
    # soportes
    for (px0,px1,bx0,bx1,fx0,fx1,face) in [(3.0,3.3,2.9,3.4,3.3,4.0,4.0),(10.7,11.0,10.6,11.1,10.0,10.7,10.0)]:
        a(f"\\draw[line width=0.6pt, fill=white] ({px0},-1.15) rectangle ({px1},1.15);")
        a(f"\\draw[line width=0.6pt, fill=white] ({bx0},-0.4) rectangle ({bx1},0.4);")
        a(f"\\draw[line width=0.4pt] ({bx0},-0.4) -- ({bx1},0.4); \\draw[line width=0.4pt] ({bx0},0.4) -- ({bx1},-0.4);")
        if acop == "sold":
            for y in (0.95,-1.1):
                a(f"\\draw[line width=0.5pt, fill=white] ({fx0},{y}) rectangle ({fx1},{y+0.15});")
            s = 1 if face==4.0 else -1
            for y in (1.1,-1.1):
                yy = y+0.0
                a(f"\\fill ({face},{yy}) -- ({face-s*0.18},{yy+ (0.0 if y>0 else 0)}) -- ({face},{yy+(0.18 if y>0 else -0.18)}) -- cycle;")
        else:
            for y0 in (0.85,-1.3):
                a(f"\\draw[line width=0.5pt, fill=white] ({fx0},{y0}) rectangle ({fx1},{y0+0.45});")
                xm=(fx0+fx1)/2
                a(f"\\node[font=\\tiny] at ({xm},{y0+0.225}) {{N\\,S}};")
    lab(3.15,2.3,3.15,1.15,"Soporte con\\\\rodamiento","south")
    if acop == "sold":
        lab(4.9,-2.35,4.0,-1.25,"Fijación por soldadura\\\\(cordones de punteo)","north")
    else:
        lab(4.9,-2.35,3.65,-1.3,"Base magnética\\\\de alta fuerza","north")
    # sujecion de herramienta
    if suj == "asiento":
        a("\\draw[line width=0.6pt, fill=white] (6.9,-0.22) rectangle (7.1,0.5);")
        a("\\fill (6.9,0.5) -- (7.1,0.5) -- (7.0,0.62) -- cycle;")
        a("\\draw[line width=0.5pt] (6.82,-0.22) rectangle (7.18,0.22);")
        lab(7.0,1.25,7.0,0.62,"Asiento transversal\\\\(cuchilla o antorcha)","south")
    elif suj == "cabezal":
        a("\\draw[line width=0.6pt, fill=white] (6.6,-0.45) rectangle (7.4,0.45);")
        for x in (6.75,7.25):
            a(f"\\draw[line width=0.4pt] ({x},-0.45) -- ({x},0.45);")
        a("\\draw[line width=0.6pt, fill=white] (6.92,0.45) rectangle (7.08,0.62);")
        a("\\fill (6.92,0.62) -- (7.08,0.62) -- (7.0,0.72) -- cycle;")
        lab(7.0,1.25,7.0,0.72,"Cabezal de arrastre\\\\(cuchilla o antorcha)","south")
    else:
        a("\\draw[line width=0.6pt, fill=white] (6.5,-0.32) rectangle (6.8,0.32);")
        a("\\draw[line width=0.6pt, fill=white] (6.8,-0.6) rectangle (6.95,0.6);")
        a("\\draw[line width=0.6pt, fill=white] (6.95,-0.6) rectangle (7.1,0.6);")
        for y in (0.45,-0.45):
            a(f"\\draw[line width=0.8pt] (6.72,{y}) -- (7.2,{y});")
        a("\\draw[line width=0.6pt, fill=white] (7.1,0.25) rectangle (7.3,0.55);")
        a("\\fill (7.3,0.55) -- (7.3,0.25) -- (7.42,0.4) -- cycle;")
        lab(7.0,1.25,7.02,0.6,"Brida rígida con pernos\\\\(cuchilla o antorcha)","south")
    # transmision
    mot = None
    if trans == "motorred":
        a("\\draw[line width=0.6pt, fill=white] (11.3,-0.6) rectangle (12.2,0.6);")
        a("\\draw[line width=0.6pt, fill=white] (12.2,-0.5) rectangle (13.8,0.5);")
        for x in [12.45+0.22*i for i in range(6)]:
            a(f"\\draw[line width=0.3pt] ({x:.2f},-0.5) -- ({x:.2f},0.5);")
        lab(12.6,1.25,12.6,0.5,"Motorreductor\\\\monofásico","south")
        mot = (13.0,-0.5); rear=(13.8,0)
    elif trans == "servo":
        a("\\draw[line width=0.6pt, fill=white, rounded corners=1pt] (11.3,-0.45) rectangle (12.0,0.45);")
        a("\\draw[line width=0.6pt, fill=white] (12.0,-0.6) rectangle (13.3,0.6);")
        a("\\draw[line width=0.6pt, fill=white] (13.3,-0.35) rectangle (13.7,0.35);")
        lab(12.6,1.25,12.6,0.6,"Servomotor con reductor\\\\planetario y encoder","south")
        mot = (12.6,-0.6); rear=(13.7,0)
    else:
        a("\\draw[line width=0.6pt, fill=white] (11.3,-0.55) rectangle (11.5,0.55);")
        a("\\draw[line width=0.6pt, fill=white] (11.3,-2.75) rectangle (11.5,-2.25);")
        a("\\draw[line width=0.5pt] (11.3,-0.55) -- (11.3,-2.25); \\draw[line width=0.5pt] (11.5,-0.55) -- (11.5,-2.25);")
        a("\\draw[line width=0.6pt, fill=white] (11.6,-2.9) rectangle (13.0,-2.1);")
        a("\\draw[line width=0.5pt] (11.5,-2.5) -- (11.6,-2.5);")
        for x in [11.85+0.22*i for i in range(5)]:
            a(f"\\draw[line width=0.3pt] ({x:.2f},-2.9) -- ({x:.2f},-2.1);")
        lab(12.4,1.25,11.4,0.55,"Polea y correa dentada","south")
        lab(12.3,-1.45,12.3,-2.1,"Motor AC","south")
        mot = (13.0,-2.5); rear=(13.0,-2.5)
    # fuente de soldadura y transporte
    a("\\draw[line width=0.6pt, fill=white] (-0.6,-3.6) rectangle (0.9,-2.6);")
    a("\\node[font=\\scriptsize, align=center] at (0.15,-3.1) {Fuente\\\\MIG};")
    if transp == "conduit":
        a("\\draw[line width=1.6pt] (0.15,-2.6) .. controls (0.15,-0.8) and (0.3,0) .. (1.0,0);")
        a("\\draw[line width=0.9pt, white] (0.15,-2.6) .. controls (0.15,-0.8) and (0.3,0) .. (1.0,0);")
        lab(1.25,-1.65,0.22,-1.6,"Cable-manguera\\\\(\\textit{conduit})","west")
    elif transp == "cadena":
        a("\\draw[line width=0.6pt] (0.0,-2.6) -- (0.0,-0.15) -- (1.0,-0.15); \\draw[line width=0.6pt] (0.3,-2.6) -- (0.3,0.15) -- (1.0,0.15);")
        y=-2.45
        while y < -0.2:
            a(f"\\draw[line width=0.4pt] (0.0,{y:.2f}) -- (0.3,{y:.2f});"); y+=0.25
        x=0.45
        while x < 1.0:
            a(f"\\draw[line width=0.4pt] ({x:.2f},-0.15) -- ({x:.2f},0.15);"); x+=0.25
        lab(0.75,-1.95,0.3,-1.6,"Cadena portacables\\\\(manguera dentro)","west")
    else:
        a("\\draw[line width=0.6pt, fill=white] (-0.8,0.6) rectangle (0.6,1.7);")
        a("\\draw[line width=0.5pt] (-0.25,1.15) circle (0.38); \\draw[line width=0.4pt] (-0.25,1.15) circle (0.1);")
        a("\\draw[line width=0.4pt] (0.25,1.0) circle (0.08); \\draw[line width=0.4pt] (0.25,1.3) circle (0.08);")
        a("\\draw[line width=1.2pt] (0.6,1.0) .. controls (0.85,0.9) and (0.75,0.1) .. (1.0,0.1);")
        a("\\draw[line width=1.6pt] (0.15,-2.6) .. controls (0.15,-1.4) and (-0.1,-0.4) .. (-0.1,0.6);")
        a("\\draw[line width=0.9pt, white] (0.15,-2.6) .. controls (0.15,-1.4) and (-0.1,-0.4) .. (-0.1,0.6);")
        lab(-0.1,2.05,-0.1,1.7,"Alimentador sobre la máquina","south")
        lab(1.25,-1.65,0.12,-1.6,"Gas y corriente","west")
    # control
    cx0,cx1 = 13.4,15.4
    a(f"\\draw[line width=0.6pt, fill=white] ({cx0},-3.7) rectangle ({cx1},-2.5);")
    if ctrl == "plc":
        a(f"\\draw[line width=0.5pt] ({cx0+0.15},-3.0) rectangle ({cx0+0.85},-2.62);")
        for i in range(3):
            a(f"\\draw[line width=0.4pt] ({cx0+0.25+0.25*i},-3.35) circle (0.07);")
        a(f"\\node[font=\\scriptsize, align=center] at ({cx0+1.45},-3.1) {{PLC\\\\+ HMI}};")
    elif ctrl == "vfd":
        a(f"\\node[font=\\scriptsize, align=center] at ({(cx0+cx1)/2},-3.1) {{Variador de\\\\frecuencia\\\\(VFD)}};")
    else:
        a(f"\\node[font=\\scriptsize, align=center] at ({(cx0+cx1)/2},-3.1) {{Micro-\\\\controlador}};")
        ex,ey = rear
        a(f"\\draw[line width=0.5pt, fill=white] ({ex},{ey-0.2}) rectangle ({ex+0.25},{ey+0.2});")
        lab(ex+0.6,ey+0.75,ex+0.12,ey+0.2,"Encoder","south")
    mx,my = mot
    a(f"\\draw[line width=0.4pt, dashed] ({cx0+0.3},-2.5) |- ({mx},{(my-2.5)/2 if my>-1 else my}) -- ({mx},{my});" if my>-1 else f"\\draw[line width=0.4pt, dashed] ({cx0},-2.8) -- ({mx},{my});")
    a("\\end{tikzpicture}")
    return "\n".join(L)

import json
M = {
 "A":  ("sold","motorred","brida","conduit","vfd"),
 "B":  ("mag","correa","asiento","cadena","uc"),
 "C":  ("mag","servo","cabezal","alim","plc"),
 "D":  ("sold","correa","asiento","conduit","plc"),
 "AD": ("sold","motorred","asiento","conduit","plc"),
}
out = {k: model(*v) for k,v in M.items()}
json.dump(out, open("/home/claude/s10/gen10.json","w"), ensure_ascii=False, indent=0)
# documento de prueba
doc = ["\\documentclass{article}\\usepackage[margin=2cm]{geometry}\\usepackage[T1]{fontenc}\\usepackage[utf8]{inputenc}\\usepackage{tikz,graphicx}\\begin{document}"]
for k,v in out.items():
    doc.append(f"\\noindent Modelo {k}\\\\\\resizebox{{\\linewidth}}{{!}}{{%\n{v}}}\\par\\bigskip")
doc.append("\\end{document}")
open("/home/claude/s10/test.tex","w").write("\n".join(doc))
