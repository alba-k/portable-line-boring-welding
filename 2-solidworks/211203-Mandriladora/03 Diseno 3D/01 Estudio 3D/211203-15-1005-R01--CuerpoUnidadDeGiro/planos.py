# Planos de la carcasa 211203-15-1005 R00 (2 mitades) y de la base 211203-15-1025 R00. Salida: PDF + PNG en esta carpeta.
import os, sys
from matplotlib.backends.backend_pdf import PdfPages
from dibujo_lib import *
from carcasa_giro import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "planos")
os.makedirs(OUT, exist_ok=True)
FECHA = "25-11-2026"
PROY = "Mandriladora portatil y sistema de recargue"

body, A, B = build_halves()
comp = A.val()      # los planos son de UNA sola mitad: la A (Y<0); la B es su espejo
base = build_base().val()
MASA_CARC = (A.val().Volume() + B.val().Volume()) * 2.70e-6
MASA_BASE = base.Volume() * 7.85e-6


def box_solid(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def half_of(shape, axis, sign, at=0.0):
    big = 400
    lo = {"x": (-big, big, -big, big, -big, big)}
    if axis == "x":
        b = box_solid(at - big if sign < 0 else at, at if sign < 0 else at + big, -big, big, -big, big)
    elif axis == "z":
        b = box_solid(-big, big, -big, big, at - big if sign < 0 else at, at if sign < 0 else at + big)
    else:
        b = box_solid(-big, big, at - big if sign < 0 else at, at if sign < 0 else at + big, -big, big)
    return shape.intersect(b)


hA = half_of(comp, 'x', -1, 0)
hB = half_of(comp, 'z', -1, 100)


def tb(titulo, codigo, escala, hoja, material, extra_revs=None):
    return dict(proyecto=PROY, titulo=titulo, codigo=codigo, escala=escala, hoja=hoja, material=material, fecha=FECHA,
                dibujo="Claude (CadQuery) - generado de 211203-15-1005 R00 Variables.txt", reviso="pendiente (Mauri / Julio)",
                revs=extra_revs or [("R00", "Primera emision: medido en el 1001 (collar, copas, sinfin debajo); STEP en el marco del 1001; parametrico y sin valores negativos", FECHA)])


def notes(sh, x, y, lines, title="NOTAS", size=6.8, w=185):
    import textwrap
    a = sh.ax
    a.text(x, y, title, fontsize=9, weight="bold", va="bottom")
    yy = y - 5
    for ln in lines:
        first = True
        for part in textwrap.wrap(ln, 95 if size >= 6.6 else 105):
            a.text(x + (0 if first else 3), yy, part, fontsize=size, va="top")
            yy -= 4.3
            first = False
        yy -= 0.8
    return yy


# =============================================================== HOJA 1: conjunto
def hoja1(pdf):
    sh = Sheet()
    sh.text(26, H - 20, "211203-15-1005 R00  CARCASA UNIDAD DE GIRO - MITAD A (Y<0).  La MITAD B es SIMETRICA (espejo respecto del plano de junta Y=0)", 13, weight="bold")
    sh.text(26, H - 26.5, "Marco: origen en el centro de la corona; Y = eje de la corona; X = eje del sinfin (motor hacia -X); Z arriba. Plano de junta Y = 0.", 7)
    s = 0.5
    # ---- vista frontal (desde -Y)
    F = View(sh, 110, 272, s, (0, -1, 0), (1, 0, 0))
    F.hlr(comp)
    F.center_h(0, -105, 105); F.center_v(0, -115, 185); F.center_h(100, -105, 105)
    F.circle(0, 0, 55); F.circle(0, 0, 66)
    F.dim_h(-99.25, 99.25, -108, -15, "198,5  [L_CUE_X]")
    F.dim_h(0, 99.25, -108, -27, "99,25  [X_CUE_Cara]")
    F.dim_v(-108, 150, 99.25, 15, "258  [Z_CUE_Alto]")
    F.dim_v(0, 100, -99.25, -15, "100  [A_SIN_COR]")
    F.dim_v(0, 150, -99.25, -30, "150  [Z_CUE_Apoyo]")
    F.dim_v(-108, 0, -99.25, -30, "108  [H_CUE_Sup]")
    F.dim_v(-108, 100, -99.25, -44, "208  [H_CUE_EjeSinfin]")
    F.dim_v(150, 180, -99.25, -15, "30  [V_CUE_Disco]")
    F.leader(38.9, -38.9, "Ø110 H7  [D_CUE_Asiento]", 14, -14)
    F.leader(33, 57.2, "6×M5 ▽12 en Ø132  [D_TAP_CircTorn]", 14, 16)
    F.leader(93, -105, "R6  [R_CUE_EsqSup]", 14, -9)
    F.leader(90.5, 140, "R30  [R_CUE_EsqApoyo]", 9, 10)
    F.label(0, -108, "VISTA A (desde -Y, cara exterior)", dy=-34)
    # ---- vista lateral (desde -X, lado motor): a la derecha de la frontal
    L = View(sh, 225, 272, s, (-1, 0, 0), (0, -1, 0))
    L.hlr(comp)
    L.center_h(100, -85, 85); L.center_v(0, 15, 185)
    L.circle(0, 100, 70); L.circle(0, 100, 36, ls=(0, (10, 2, 1.5, 2)))
    L.dim_h(0, 56.5, -108, -15, "56,5  [L_CUE_Mitad]")
    L.dim_h(-80, 80, 180, 9, "Ø160  [2·R_CUE_Disco]")
    L.leader(-49.5, 149.5, "4×M6 ▽14 en Ø140 [D_CUE_CircM6] a 53,56° [A_CUE_M6]", -10, 18, ha="right")
    L.leader(0, 126, "Ø52 H7  [D_ROD_SIN_Ext]", -22, 14, ha="right")
    L.leader(80, 100, "cara plana Ø160, Ra 1,6, planitud 0,02", 8, 6)
    L.label(0, -108, "VISTA B (desde -X)", dy=-26)
    # ---- vista superior
    T = View(sh, 95, 112, s, (0, 0, -1), (-1, 0, 0))
    T.hlr(comp)
    T.center_v(0, -88, 88)
    T.line((-105, 0), (105, 0), lw=0.5, ls=(0, (14, 2, 2, 2)))
    T.tag(100, 0, "plano de junta Y=0", 6.5, dx=7, ha="left")
    T.dim_h(-99.25, 99.25, -56.5, -13, "198,5  [L_CUE_X]")
    T.dim_v(-56.5, 0, 99.25, 14, "56,5  [L_CUE_Mitad]")
    T.dim_h(-45, 45, 0, 12, "90  [2·X_CUE_TopM5]"); T.dim_v(-36, 0, -45, -12, "36  [Y_CUE_TopM5A]")
    T.dim_h(45, 99.25, -36, -10, "54,25  [X_CUE_BordeM5]", tsize=6.5)
    T.dim_v(-56.5, -36, 45, 12, "20,5  [Y_CUE_BordeM5A]", tsize=6.5)
    T.leader(45, 36, "2×M5 ▽8 en esta mitad (cara Z-108)", 14, 18)
    T.label(0, -52.5, "VISTA C (desde -Z: cara superior, caja del avance)", dy=-22)
    # ---- seccion A-A (plano X=0, mirando desde +X)
    SA = View(sh, 350, 272, s, (1, 0, 0), (0, 1, 0))
    hA = half_of(comp, "x", -1, 0)
    SA.hlr(hA, lw=0.8)
    SA.section(comp, (0, 0, 0), (1, 0, 0))
    SA.center_h(0, -62, 62); SA.center_h(100, -62, 62)
    SA.dim_v(-108, 150, 56.5, 14, "258  [Z_CUE_Alto]")
    SA.dim_h(-56.5, 0, -108, -14, "56,5  [L_CUE_Mitad]")
    SA.dim_v(0, 100, -56.5, -14, "100  [A_SIN_COR]")
    SA.leader(0, 90, "Ø180 cavidad  [D_CUE_Cavidad]", -30, 14, ha="right")
    SA.leader(-40, 55, "D (detalle, hoja 4)", -2, 22, ha="right")
    SA.label(0, -108, "SECCION A-A (X = 0)", dy=-24)
    # ---- seccion B-B (plano Z=100, mirando desde arriba)
    SB = View(sh, 470, 272, s, (0, 0, 1), (1, 0, 0))
    hB = half_of(comp, "z", -1, 100)
    SB.hlr(hB, lw=0.8)
    SB.section(comp, (0, 0, 100), (0, 0, 1))
    SB.center_h(0, -105, 105); SB.center_v(0, -88, 88)
    SB.dim_h(-99.25, 0, -80, -14, "99,25  [X_CUE_Cara]"); SB.dim_h(0, 99.25, -80, -14, "99,25  [X_CUE_Cara]")
    SB.dim_h(-78.25, 78.25, 28, 14, "156,5  [2·X_CUE_Tunel]  (tunel Ø56 [2·R_CUE_Tunel])")
    SB.leader(95, -8, "E (detalle, hoja 4)", 4, -20)
    SB.label(0, -80, "SECCION B-B (Z = 100)", dy=-20)
    # ---- recuadro de la mitad B
    sh.box(398, 330, 188, 62, 0.9)
    sh.text(401, 388, "MITAD B = ESPEJO DE LA A (Simetria respecto del plano Y = 0)", 8.5, weight="bold")
    for k, t in enumerate(["Hacerla con Simetria en SolidWorks. Diferencias de la B respecto de la A:",
                           "1) Longitud 52,5 mm (la A mide 56,5): el eje hueco queda 2 mm hacia la A.",
                           "2) Los 9 agujeros de la junta (P1-P9) son PASANTES Ø6,6 con caja Ø11 ▽6,5; en la A son roscados M6 ▽14.",
                           "3) Los 2 M6 de la linterna, los 2 M5 de la cara superior y los 6 M5 de la tapa +Y son los de Y>0.",
                           "4) Los pasadores D6 llevan ▽10 en cada mitad."]):
        sh.text(401, 381 - 5.2 * k, t, 6.8)
    # ---- notas
    global NOTAS_GEN
    NOTAS_GEN = [
        "0. Entre corchetes [ ] va el NOMBRE DE LA VARIABLE del archivo 211203-15-1005-R00--CuerpoUnidadDeGiro--Variables.txt que da esa cota.",
        "1. PIEZA FUNDIDA (decision de Json): aluminio fundido en molde de arena AlSi10Mg/A356-T6 (PROPUESTA; la masa del cajetin usa 2,70 g/cm³). Este plano es de la pieza MECANIZADA.",
        "2. ESTA HOJA ES SOLO LA MITAD A. La MITAD B es su espejo respecto de Y = 0 (ver recuadro). Union: 9 tornillos M6×70 y 2 pasadores D6 (hoja 2).",
        "3. Mecanizar las dos mitades unidas y pasadas: asientos Ø110 H7 y Ø52 H7 y el tunel, con las mitades atornilladas.",
        "4. Ra 1,6 en asientos de copas y plano de junta; Ra 3,2 en caras de apoyo; el resto Ra 6,3.",
        "5. Coaxialidad Ø110 / Ø110: 0,02. Perpendicularidad de las caras Y a su eje: 0,02. Paralelismo de las caras X: 0,03.",
        "6. Distancia entre ejes sinfin - corona 100 ±0,03 (afecta el contacto de los dientes; PROPUESTA de tolerancia).",
        "7. Fundicion (PROPUESTAS): sobremedida de mecanizado 3 mm por cara en asientos, junta, caras de apoyo y de linterna; desmoldeo 1,5° en paredes exteriores respecto del plano de junta; radios de fundicion R3 min.; espesor de pared >= 8 (placas-hombro de 5 mm). Chaflanes de entrada 1×45°. Roscas segun hoja 2.",
        "8. Sellar la junta con sellador anaerobico de plano; sin junta de papel (no varia la distancia entre ejes).",
        "9. Cotas supuestas o provisionales: ver hoja 3. Patron M5 de la cara superior (Z-108): PROVISIONAL. Patron M6 a 53,56° = 45° + giro del motor en el 1001.",
        "10. Anchos de copa medidos en las piezas del 1001: C = 13 (30205) y C = 19 (32014X; catalogo 20). Apoyo en la base = lado Z+150; cara superior = Z-108 (caja del avance).",
    ]
    sh.text(398, 322, "NOTAS GENERALES: ver hoja 2 (abajo a la izquierda).", 8, weight="bold")
    sh.text(398, 316, "Fundida (propuesta), sobremedida 3 mm, desmoldeo 1,5°, R3.", 6.8)
    sh.titleblock(tb("Carcasa - MITAD A (la B es su espejo)", "211203-15-1005 R00", "1:2", "1 / 4",
                     f"Al 6061-T6 (prop.) - {MASA_CARC:.2f} kg"))
    sh.save(pdf, os.path.join(OUT, "211203-15-1005 R00 Carcasa unidad de giro - hoja 1.png"))



# =============================================================== HOJA 4: detalles de los asientos (4:1)
def hoja4(pdf):
    sh = Sheet()
    sh.text(26, H - 20, "211203-15-1005 R00  DETALLES DE LOS ASIENTOS DE LAS COPAS - MITAD A", 13, weight="bold")
    sh.text(26, H - 26.5, "Entre corchetes [ ] va el nombre de la variable del archivo ...R00--CuerpoUnidadDeGiro--Variables.txt", 7)
    k = 4.0
    # ---- DETALLE D: asiento de la copa 32014X (corte A-A, Y negativo)
    D = View(sh, 0, 0, k, (1, 0, 0), (0, 1, 0))
    D.ox, D.oy = 40 - k * (-60), 130 - k * 45
    D.clip = (-60, -24, 45, 85)
    D.hlr(hA, lw=1.1); D.section(comp, (0, 0, 0), (1, 0, 0))
    D.dim_h(-56.5, -33, 55, 14, "23,5  [H_CUE_Asiento]", tsize=9)
    D.dim_h(-33, -28, 50, -10, "5  [H_CUE_Placa]", tsize=9)
    D.dim_v(50, 55, -33, 9, "5  (55-50)", tsize=9)
    D.leader(-45, 55, "Ø110 H7  [D_CUE_Asiento]   Ra 1,6", 30, 60, tsize=9)
    D.leader(-30.5, 50, "Ø100  [D_CUE_Hombro]", 20, -22, tsize=9)
    D.leader(-26, 78, "cavidad Ø180  [D_CUE_Cavidad]", -18, 14, tsize=9, ha="right")
    D.ax.add_patch(Rectangle(D.P(-60, 45), k * 36, k * 40, fill=False, lw=0.9, ec="k"))
    D.ax.text(*D.P(-60, 85), "DETALLE D  (esc. 4:1)  asiento copa 32014X", fontsize=11, weight="bold", va="bottom")
    D.ax.text(*D.P(-56.5, 45), "cara tapa 1004", fontsize=8, va="top", ha="center")
    # ---- DETALLE E: asiento de la copa 30205 (corte B-B)
    E = View(sh, 0, 0, k, (0, 0, 1), (1, 0, 0))
    E.ox, E.oy = 260 - k * 70, 130 - k * (-32)
    E.clip = (70, 102, -32, 0)
    E.hlr(hB, lw=1.1); E.section(comp, (0, 0, 100), (0, 0, 1))
    E.dim_h(83.25, 99.25, -26, -12, "16  [X_CUE_Cara - X_CUE_CopaInt]", tsize=9)
    E.dim_h(78.25, 83.25, -23, 10, "5  [T_CUE_Placa]", tsize=9)
    E.leader(90, -26, "Ø52 H7  [D_ROD_SIN_Ext]   Ra 1,6", 10, 60, tsize=9, ha="right")
    E.leader(81, -23, "Ø46  [2*R_CUE_PlacaSin]", -30, 40, tsize=9, ha="right")
    E.leader(74, -28, "Ø56  [2*R_CUE_Tunel]", 6, -34, tsize=9)
    E.ax.add_patch(Rectangle(E.P(70, -32), k * 32, k * 32, fill=False, lw=0.9, ec="k"))
    E.ax.text(*E.P(70, 0), "DETALLE E  (esc. 4:1)  asiento copa 30205", fontsize=11, weight="bold", va="bottom")
    E.tag(99.25, -32, "cara tapas 1012/1013", 8, dy=-4, ha="center", va="top")
    sh.titleblock(tb("Carcasa - MITAD A: detalles de asientos", "211203-15-1005 R00", "4:1", "4 / 4",
                     f"Al 6061-T6 (prop.) - {MASA_CARC:.2f} kg"))
    sh.save(pdf, os.path.join(OUT, "211203-15-1005 R00 Carcasa unidad de giro - hoja 4.png"))

# =============================================================== HOJA 2: mitades A y B + tabla de agujeros
def hoja2(pdf):
    sh = Sheet()
    sh.text(26, H - 20, "211203-15-1005 R00  CARCASA - MITAD A (Y<0): CARA DE JUNTA Y AGUJEROS  (la B es su espejo)", 13, weight="bold")
    sh.text(26, H - 26.5, "Posiciones de los agujeros como DISTANCIA desde los bordes (todas positivas, con el nombre de la variable entre corchetes). Profundidades medidas desde la cara indicada.", 7)
    s = 0.5
    VA = View(sh, 115, 272, s, (0, 1, 0), (-1, 0, 0))
    VA.hlr(A.val())
    for Vw, sgn, name in ((VA, -1, "MITAD A (Y<0)  vista desde la junta (+Y)"),):
        Vw.center_h(0, -105, 105); Vw.center_v(0, -115, 185); Vw.center_h(100, -105, 105)
        Vw.dim_h(-99.25, 99.25, -108, -14, "198,5")
        Vw.dim_v(-108, 150, -99.25, -14, "258")
        for i, (x, z) in enumerate(SPLIT_BOLTS):
            Vw.tag(sgn * x, z, f"P{i+1}", 6, dx=0, dy=7.5, box=True)
        for i, (x, z) in enumerate(PINS):
            Vw.tag(sgn * x, z, f"G{i+1}", 6, dx=0, dy=-7.5, box=True)
        Vw.label(0, -108, name, dy=-24, size=9)
    VA.leader(-69, -102, "M6 en A: Ø5 ▽14 (roscados)", 10, -10)
    for idx, (nm, xb) in enumerate([("P1", 37.25), ("P2", 99.25), ("G1", 134.25), ("P3", 161.25)]):
        VA.dim_h(99.25 - xb, 99.25, 150, 8 + 9 * idx, f"{xb:g} [XB_CUE_{nm}]", tsize=6.5)
    for idx, (nm, zb) in enumerate([("P1", 12), ("P4", 87), ("P8", 192), ("P6", 231), ("G2", 246)]):
        VA.dim_v(150 - zb, 150, -99.25, -(10 + 9 * idx), f"{zb:g} [ZB_CUE_{nm}]", tsize=6.5)
    # tabla de agujeros
    rows = [["Ref", "Descripcion", "Desde borde lado motor", "Desde cara de apoyo", "Detalle"]]
    for i, (x, z) in enumerate(SPLIT_BOLTS):
        rows.append([f"P{i+1}", "Tornillo de junta ISO 4762 M6×70", f"{x + X_CARA:g}  [XB_CUE_P{i+1}]", f"{Z_APOYO - z:g}  [ZB_CUE_P{i+1}]", "B: Ø6,6 pas. + Ø11 ▽6,5 | A: M6 (Ø5) ▽14"])
    for i, (x, z) in enumerate(PINS):
        rows.append([f"G{i+1}", "Pasador de centrado D6 (H7 en A y B)", f"{x + X_CARA:g}  [XB_CUE_G{i+1}]", f"{Z_APOYO - z:g}  [ZB_CUE_G{i+1}]", "▽10 en cada mitad (desde la junta)"])
    yb = table(sh, 352, 392, [9, 46, 44, 44, 58], rows, rowh=5.0, size=6.3, title="TABLA 1 - AGUJEROS EN EL PLANO DE JUNTA (distancias desde los bordes)")
    rows2 = [["Grupo", "Cantidad y rosca", "Posicion", "Desde la cara", "Profundidad"],
             ["Tapa 1004 (x2 caras Y)", "6×M5 (Ø4,2 de macho)", "Ø132 a 0/60/120...°  (SUPUESTO el ángulo)", "Y=-56,5 y Y=+52,5", "▽12"],
             ["Tapas 1012/1013", "4×M5 por cara", "Ø72 a 45° del eje del sinfín (SUPUESTO)", "X=±99,25", "▽12"],
             ["Linterna 1024", "4×M6 (Ø5)", "Ø140 a 53,56° (45° + 8,56° giro del motor), centrado en el sinfin", "X=-99,25", "▽14"],
             ["Caja del avance", "4×M5 (decision de diseno)", "±45 [X_CUE_TopM5]; borde 54,25 [X_CUE_BordeM5]; junta 36/32 [Y_CUE_TopM5A/B]", "cara superior", "▽8"],
             ["Pie / base 1025", "4×M8 (Ø6,8)", "±75 [X_CUE_PieM8]; borde 24,25 [X_CUE_BordeM8]; junta 35/40 [Y_CUE_PieM8A/B]", "cara de apoyo", "▽15"],
             ["Tapon vaciado", "M12×1,5 (Ø10,5)", "X=20; Y=12", "Z=+150 (hacia el tunel)", "▽26 al tunel"],
             ["Tapon llenado / nivel", "M12×1,5", "Y=12; Z=60 (se llena hasta rebosar)", "X=+99,25", "▽36 a cavidad"]]
    table(sh, 352, yb - 14, [30, 30, 100, 26, 20], rows2, rowh=5.0, size=5.8, title="TABLA 2 - OTROS AGUJEROS ROSCADOS (en conjunto)")
    notes(sh, 26, 176, NOTAS_GEN, size=6.6)
    notes(sh, 215, 176, [
        "• Plano de junta Y = 0: rectificado, Ra 1,6, planitud 0,02. Contiene el eje del sinfin y es el plano medio de la corona.",
        "• Montaje: mitad A (Y<0) recibe el conjunto eje-corona y el sinfin con sus copas; la mitad B (espejo) cierra por +Y.",
        "• Pernos M6×70 ISO 4762 clase 8.8; par propuesto 10 N·m (validar).  Pasadores D6 m6 colocados antes del mecanizado de los asientos.",
        f"• Mitad A: {A.val().Volume()/1e3:.1f} cm³ ({A.val().Volume()*2.7e-6:.2f} kg en Al).  Mitad B: {B.val().Volume()/1e3:.1f} cm³ ({B.val().Volume()*2.7e-6:.2f} kg en Al).  Valores teoricos.",
    ], title="NOTAS DE LA JUNTA", size=6.6)
    sh.titleblock(tb("Carcasa - MITAD A: junta y agujeros", "211203-15-1005 R00", "1:2", "2 / 4",
                     f"Al 6061-T6 (prop.) - {MASA_CARC:.2f} kg"))
    sh.save(pdf, os.path.join(OUT, "211203-15-1005 R00 Carcasa unidad de giro - hoja 2.png"))


# =============================================================== HOJA 3: relacion de cotas (reverso)
def hoja3(pdf):
    sh = Sheet()
    sh.text(26, H - 20, "211203-15-1005 R00  RELACION DE COTAS (REVERSO): DE DONDE SALE CADA COTA", 13, weight="bold")
    sh.text(26, H - 26.5, "D = dato de un .txt del proyecto; C = calculada con datos; S = SUPUESTO a confirmar; P = propuesta de diseno; CAT = catalogo del fabricante (confirmar en la pieza comprada).", 7)
    rows = [["N", "Cota en la carcasa", "Valor", "Se obtiene de", "Pieza vecina", "T"]]
    R = [
        ("Distancia entre ejes sinfin-corona", "100", "A_SIN_COR = (D_COR_Prim + D_SIN_Prim)/2 = (160+40)/2 ; MEDIDO en el 1001: ejes a 100 en Y", "1009 corona, 1010 sinfin", "D"),
        ("Cara de tapas 1012/1013 desde el centro del filete", "99,25", "30+50+16,25+3 ; VERIFICADO: tapa 1013 en Zg 208,5, filete en Zg 109,25", "1010, 1012, 1013", "D"),
        ("   sin lainas bajo las tapas del sinfin", "0", "Medido en el 1001: la espiga de la 1013 llega a Zg 205,5 = cara delantera de la copa", "1012, 1013", "D"),
        ("Cara delantera de la copa 30205", "96,25", "L_SIN_Rosca/2 + L_SIN_Libre + T_ROD_SIN ; medido: copa hasta Zg 205,5", "30205", "D"),
        ("Cara trasera de la copa 30205 (hombro)", "83,25", "96,25 - C_ROD_SIN ; C_ROD_SIN = 13 MEDIDO en la copa del 1001", "30205", "D"),
        ("Placa-hombro 30205: espesor / agujero", "5 / Ø46", "T_CUE_Placa ; Ø46 = Da (confirmar en catalogo Timken)", "30205", "P"),
        ("Fin del tunel Ø56 del sinfin", "78,25", "83,25 - T_CUE_Placa = 78,25", "filete Ø48", "C"),
        ("Tunel Ø56", "Ø56", "D_SIN_Ext + 2×4 de holgura radial", "1010 (D_SIN_Ext = 48)", "P"),
        ("Asiento de copa 30205", "Ø52 H7", "D_ROD_SIN_Ext = 52 ; medido R26,0", "30205", "D"),
        ("Cara de tapas 1004: mitad A / mitad B (desde la junta)", "56,5 / 52,5", "A: L_CUE_Mitad = Y_CUE_Mitad + E_CUE_Eje = 54,5 + 2 ; B: L_CUE_MitadB = 54,5 - 2", "1002, 1004", "C"),
        ("   centro del eje hueco respecto de la corona", "2 (E_CUE_Eje)", "MEDIDO: collar del eje hueco hacia +Y (x global +); eje de -72 a +68 en el 1001", "1002", "D"),
        ("Longitud entre caras de tapas 1004 (L_CUE)", "109", "L_EJH_Total - 2(L_EJH_Reten - L_TAP_Espiga) - 2 T_LAI = 140 - 30 - 1", "1005 R00 (igual)", "D"),
        ("Cara delantera de la copa 32014X (desde la junta)", "52 / 48", "P_CUE_CopaDelA / P_CUE_CopaDelB = cara de tapa - (L_TAP_Espiga - T_LAI) ; medido en las copas del 1001", "1004, 32014X", "D"),
        ("Cara trasera de la copa 32014X (hombro, desde la junta)", "33 / 29", "O_CUE_Asiento / P_CUE_CopaIntB = cara delantera - C_ROD ; C_ROD = 19 MEDIDO (catalogo 20)", "32014X", "D"),
        ("Placas-hombro 32014X: espesor / agujero", "5 / Ø100", "T_CUE_Placa ; Ø100 ≈ Db 100,08 de la tapa 1004", "32014X", "P"),
        ("Cavidad de la corona", "Ø180 ; prof. 28 (A) / 24 (B)", "D_CUE_Cavidad = D_COR_Ext + 12 ; H_CUE_Cavidad = O_CUE_Asiento - T_CUE_Placa", "1009 (D_COR_Ext 168, B_COR 30)", "P"),
        ("Asiento de copa 32014X", "Ø110 H7", "D_ROD_Ext = 110", "32014X", "D"),
        ("Tornillos M5 de tapas 1004", "6 en Ø132", "D_TAP_CircTorn = 132 (angulo de partida 0°: SUPUESTO)", "1004", "D+S"),
        ("Tornillos M5 de tapas 1012/1013", "4 en Ø72 (45°)", "D_TAP_SIN_CircTorn = 72 ; el angulo de 45° es supuesto", "1012, 1013", "D+S"),
        ("Cara plana lado motor Ø160, 4×M6 en Ø140", "Ø160 / Ø140 / 53,56°", "D_LIN_BridaCaja 160 ; D_LIN_CircCaja 140 ; angulo = 45° + A_GIRO_MOTOR (8,56° medido)", "1024 linterna R05", "D"),
        ("Distancia brida del motor - cara de la carcasa", "133,77", "MEDIDO en el 1001: brida Zg 342,27 - cara Zg 208,5. La linterna R05 mide 128,07: FALTAN 5,7", "1024, motor WEG", "D"),
        ("Tapa 1013 dentro del bolsillo de la linterna", "10 de 11", "T_TAP_SIN_Brida = 10 ; H_LIN_Bolsillo = 11 (cuando la linterna llegue a la cara)", "1013, 1024", "D"),
        ("Posicion del eje del sinfin", "100 del eje de la corona", "MEDIDO: sinfin DEBAJO de la corona en el 1001 (Yg sinfin 0, corona +100)", "1001", "D"),
        ("Cara de apoyo (lado sinfin)", "150 del eje", "Z_CUE_Sinfin + 50 (paredes >= 10 sobre el tunel); propuesta", "base 1025", "P"),
        ("Cara superior (lado corona)", "108 del eje", "H_CUE_Sup = R_CUE_CavCor + 18 = 108 (hacia el lado de la corona) ; caja del avance", "caja del avance", "P"),
        ("Disco de la cara de la linterna", "Ø160 × 16", "D_LIN_BridaCaja ; espesor propuesto", "1024", "P"),
        ("Patron M5 de la cara superior", "4× (±45; -32/+36)", "PROVISIONAL: falta el patron real de la caja del avance", "caja del avance", "S"),
        ("Posicion de la pieza en el 1001", "Xg=Y; Yg=100-Z; Zg=109,25-X", "MEDIDO: el origen de la pieza coincide con el del ensamble (Fijo)", "1001", "D"),
    ]
    for i, r in enumerate(R):
        rows.append([str(i + 1), r[0], r[1], r[2], r[3], r[4]])
    yb = table(sh, 26, 384, [8, 74, 36, 140, 38, 10], rows, rowh=4.45, size=6.0, title="TABLA 3 - RELACION DE COTAS")
    # --- esquema de la cadena X sobre la seccion B-B (escala 0.9) y de la cadena Y sobre la A-A (0.55)
    import textwrap
    SBc = View(sh, 150, 150, 0.75, (0, 0, 1), (1, 0, 0))
    SBc.hlr(hB, lw=0.7); SBc.section(comp, (0, 0, 100), (0, 0, 1))
    SBc.center_v(0, -85, 85)
    for (u1, u2, t) in ((0, 30, "30"), (30, 80, "50"), (80, 96.25, "16,25"), (96.25, 99.25, "3")):
        SBc.dim_h(u1, u2, -80, -9, t, tsize=7)
    SBc.dim_h(0, 99.25, -80, -20, "99,25 cara de la carcasa", tsize=7)
    SBc.dim_h(83.25, 99.25, 80, 6, "16 asiento", tsize=7)
    SBc.dim_h(78.25, 83.25, 80, 15, "5 placa", tsize=7)
    SBc.ax.text(*SBc.P(15, -80), "media rosca", fontsize=5.5, ha="center", va="top", rotation=0)
    SBc.ax.text(*SBc.P(55, -80), "tramo D32 (L_SIN_Libre)", fontsize=5.5, ha="center", va="top")
    SBc.ax.text(150, 62, "ESQUEMA CADENA X (sinfin): origen = centro del filete", fontsize=8, weight="bold", ha="center")
    SAc = View(sh, 345, 148, 0.55, (1, 0, 0), (0, 1, 0))
    SAc.hlr(hA, lw=0.7); SAc.section(comp, (0, 0, 0), (1, 0, 0))
    SAc.dim_h(-56.5, 0, -108, -8, "56,5", tsize=7); SAc.dim_h(0, 52.5, -108, -8, "52,5", tsize=7)
    SAc.dim_v(0, 100, -56.5, -10, "100", tsize=7)
    SAc.ax.text(345, 62, "ESQUEMA CADENA Y/Z", fontsize=8, weight="bold", ha="center", va="top")
    chains = [
        "CADENA X (sinfin): centro del filete → 30 (media rosca) → 50 (tramo D32) → 16,25 (T del 30205) → 3 (espiga de la tapa) = 99,25 = cara de la carcasa. Hombro de la copa: 96,25 - 13 = 83,25; fin del tunel: 78,25 (placa de 5).",
        "CADENA Y (corona): plano medio de la corona (Y = 0). Eje hueco de 140 centrado en Y = -2 (extremos -72 y +68; collar hacia +Y). Cara de tapa 1004 = ±54,5 - 2 = -56,5 / +52,5. Copa delantera = cara ± 4,5 = -52 / +48. Hombro = copa ± 19 = -33 / +29.",
        "CADENA Z: eje de la corona (Z = 0) → 100 (A_SIN_COR) = eje del sinfin y del motor → +50 = cara de apoyo Z = 150.  Cara superior Z = -108 = -(90 + 18).  En el 1001: Yg = 100 - Z.",
        "CADENA DEL MOTOR (medida en el 1001): brida del motor Zg = 342,27 → cara exterior de la tapa 1013 Zg = 218,5 (123,77) → 10 → cara de la carcasa Zg = 208,5 (133,77). La linterna R05 llega a Zg = 214,2: falta 5,7 mm.",
        "Variables SolidWorks de esta pieza: 211203-15-1005-R00--CuerpoUnidadDeGiro--Variables.txt (ActualizarVariables.bat).",
    ]
    yy = 246
    sh.ax.text(398, yy + 4, "CADENAS DE COTAS", fontsize=9, weight="bold")
    for c in chains:
        for ln in textwrap.wrap(c, 92):
            sh.ax.text(398, yy - 2, ln, fontsize=6.4, va="top"); yy -= 4.3
        yy -= 3
    sh.titleblock(tb("Carcasa - relacion de cotas (reverso)", "211203-15-1005 R00", "s/e", "3 / 4", "—"))
    sh.save(pdf, os.path.join(OUT, "211203-15-1005 R00 Carcasa unidad de giro - hoja 3.png"))


# =============================================================== BASE 1025 (marco del ensamble 1001: Xg, Yg, Zg)
def hoja_base(pdf):
    sh = Sheet()
    sh.text(26, H - 20, "211203-15-1025 R01  BASE, PEDESTAL Y CUNAS DEL MOTOR", 13, weight="bold")
    sh.text(26, H - 26.5, "Dibujada en el marco del ensamble 211203-30-1001 (origen del ensamble). Eje del sinfin y del motor = Zg (Xg = Yg = 0). SUPUESTO: +Yg es 'arriba' (el sinfin queda debajo de la corona).", 7)
    s = 0.5
    z0, z1 = ZG_FILETE - (X_CARA + 25.0), ZG_FILETE + 470.0
    yb, y_ap = Y_PLACA_TOP, YG_CORONA - Z_APOYO
    ox = 60 - z0 * s
    # --- vista superior: horizontal = Zg, vertical = Xg
    Tv = View(sh, ox, 318, s, (0, 1, 0), (0, 0, 1))
    Tv.hlr(base, lw=1.0)
    Tv.center_h(0, z0 - 10, z1 + 10)
    for zc in Z_CUNAS:
        Tv.line((zc, -118), (zc, 118), lw=0.3, ls=(0, (10, 2, 1.5, 2)))
    Tv.dim_h(z0, z1, -115, -14, "594,25")
    Tv.dim_v(-115, 115, z0, -14, "230")
    Tv.dim_h(Z_CUNAS[0], Z_CUNAS[1], 115, 10, "90"); Tv.dim_h(ZG_FILETE, Z_CUNAS[0], 115, 10, "320"); Tv.dim_h(z0, ZG_FILETE, 115, 10, "124,25")
    ZM = [ZG_FILETE - x for x, y in FOOT_M8]
    Tv.dim_h(min(ZM), max(ZM), -35, -9, "150")
    Tv.dim_v(-g("Y_CUE_PieM8A"), g("Y_CUE_PieM8B"), max(ZM), 9, "75")
    Tv.leader(ZG_FILETE - PLUG_DRAIN[0], PLUG_DRAIN[1], "Ø30 acceso al tapon", 6, 24)
    Tv.leader(max(ZM), g("Y_CUE_PieM8B"), "4×Ø9 (M8 de la carcasa)", 14, 22)
    Tv.leader(z0 + 15, -95, "4×Ø11 fijacion (PROVISIONAL)", 12, 14)
    Tv.label(ZG_FILETE + 200, -115, "VISTA SUPERIOR (desde +Yg)", dy=-22)
    # --- vista lateral (desde -Xg): horizontal = Zg, vertical = Yg
    Sv = View(sh, ox, 150, s, (-1, 0, 0), (0, 0, 1))
    Sv.hlr(base, lw=1.0)
    Sv.center_h(0, z0 - 10, z1 + 10)
    Sv.dim_v(yb - T_BASE, yb, z0, -12, "12")
    Sv.dim_v(yb, y_ap, ZG_FILETE - X_CARA, -12, "60")
    Sv.dim_v(yb, 0, Z_CUNAS[1], 12, "110 (hasta el eje del motor)")
    Sv.leader(Z_CUNAS[0], -60, "cuna: corte R101 (motor R99,3)", 22, -24)
    Sv.tag(ZG_FILETE + 70, y_ap + 4, "carcasa 1005 (apoya aqui)", 6.5, dy=4)
    Sv.dim_h(ZG_FILETE - X_CARA, ZG_FILETE + X_CARA - L_BOSS - 0.5, yb, -15 - 12, "pedestal 182,5")
    Sv.label(ZG_FILETE + 200, yb - T_BASE, "VISTA LATERAL (desde -Xg)", dy=-30)
    # --- vista frontal (desde +Zg, lado del motor): horizontal = Xg, vertical = Yg
    Fv = View(sh, 480, 215, s, (0, 0, 1), (1, 0, 0))
    Fv.hlr(base, lw=1.0)
    Fv.center_v(0, yb - T_BASE - 8, 12); Fv.center_h(0, -125, 125)
    Fv.dim_h(-115, 115, yb - T_BASE, -12, "230")
    Fv.dim_v(yb - T_BASE, 0, 115, 12, "122")
    Fv.leader(-70, -70, "R101", -16, 14, ha="right")
    Fv.label(0, yb - T_BASE, "VISTA FRONTAL (desde +Zg)", dy=-22)
    notes(sh, 26, 64, [
        "1. Acero A36 (propuesta): placa 12 mm + 2 muros de pedestal 20 mm + 2 cunas de 12 mm, soldados (cordon de angulo a=4, PROPUESTA).",
        "2. El motor WEG W22 100L (31,5 kg) no tiene patas: va en las dos cunas (Zg = 429,25 y 519,25). FALTA la abrazadera (no disenada).",
        "3. La carcasa apoya en su cara Z+150 (Yg = -50) sobre los 2 muros y se atornilla con 4 M8 desde abajo (Ø9). El disco D160 queda libre.",
        "4. Cotas en el marco del ensamble: la linterna 1024, el motor y el sinfin ya estan en Zg. SUPUESTO: +Yg es 'arriba'.",
    ], title="NOTAS", size=6.3)
    rows = [["Cota", "Valor", "Origen", "T"],
            ["Eje del sinfin / motor", "Xg=0, Yg=0", "MEDIDO en el 1001 (sinfin a lo largo de Zg)", "D"],
            ["Radio maximo del motor", "99,3", "STEP WEG DM13317473 (medido)", "D"],
            ["Corte de las cunas", "R101", "99,3 + 1,7 de holgura", "P"],
            ["Cunas Zg = 429,25 / 519,25", "320 / 410 del filete", "bajo el cuerpo del motor (Zg 342 a 658)", "P"],
            ["Cara de apoyo de la carcasa", "Yg = -50", "100 - Z_CUE_Apoyo (150)", "C"],
            ["Cara superior de la placa", "Yg = -110", "bajo la cuna y el pedestal; propuesta", "P"],
            ["M8 de la carcasa", "X=±75; Y=-35/+40", "X_CUE_PieM8, Y_CUE_PieM8A/B de la 1005 R00", "P"]]
    table(sh, 410, 392, [52, 34, 76, 8], rows, rowh=4.8, size=6.0, title="RELACION DE COTAS (RESUMEN)")
    sh.titleblock(tb("Base, pedestal y cunas del motor", "211203-15-1025 R01", "1:2", "1 / 1", f"Acero A36 (prop.) - {MASA_BASE:.1f} kg",
                     [("R01", "Pedestal bajo la carcasa; marco del ensamble 1001; M8 a X=±75", FECHA), ("R00", "Primera emision (STEP)", FECHA)]))
    sh.save(pdf, os.path.join(OUT, "211203-15-1025 R01 Base y cuna del motor.png"))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "carcasa"):
        with PdfPages(os.path.join(OUT, "211203-15-1005 R00 Carcasa unidad de giro.pdf")) as pdf:
            hoja1(pdf); hoja2(pdf); hoja3(pdf); hoja4(pdf)
    if what in ("all", "base"):
        with PdfPages(os.path.join(OUT, "211203-15-1025 R01 Base y cuna del motor.pdf")) as pdf:
            hoja_base(pdf)
    print("ok")
