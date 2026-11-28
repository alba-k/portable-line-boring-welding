# Render de la idea del carro (piezas reales: carcasa 1005 R03, husillo y tuerca Accu) con etiquetas.
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import carro_avance as K
B = r"D:\5th-semester\[IMT-211] CAD, CAE Y PROTOTIPADO (ASTURIZAGA HURTADO DE MENDOZA DANIEL RAUL)\Project\Mandriladora\2-solidworks\2112nn-Mandriladora" + "\\"
GIRO = B + r"03 Diseno 3D\01 Estudio 3D\211203-15-1005-R01--CuerpoUnidadDeGiro\211203-15-1005-R03--CuerpoUnidadDeGiro.step"
TUE = B + r"04 Componentes\03 Transmision\_origen\Tuerca--Tr16x4-1R-F-BR--Accu\385959-N-Tr16x4-1R-F-BR.stp"
HUS = B + r"04 Componentes\03 Transmision\_origen\Husillo--Tr16x4-1R--Accu\Husillo--Tr16x4-1R-400-C45--Accu.stp"

def tris(shape, tol=0.5, ang=0.4):
    v, t = shape.tessellate(tol, ang)
    v = np.array([[p.x, p.y, p.z] for p in v], float)
    return v[np.array(t, dtype=int)] if len(t) else np.zeros((0, 3, 3))

def render(items, direction, W=1100, H=760, ss=2, up=(0, 1, 0), light=(-0.3, 0.5, 0.8), bg=(246, 247, 249)):
    d = np.array(direction, float); d /= np.linalg.norm(d)
    r = np.cross(d, np.array(up, float)); r /= np.linalg.norm(r); u = np.cross(r, d)
    L = np.array(light, float); L /= np.linalg.norm(L)
    pts = np.concatenate([t for t, _ in items]).reshape(-1, 3)
    px, py = pts @ r, pts @ u
    sc = min(W * ss * 0.86 / (px.max() - px.min()), H * ss * 0.80 / (py.max() - py.min()))
    cx, cy = (px.max() + px.min()) / 2, (py.max() + py.min()) / 2
    Wp, Hp = W * ss, H * ss
    zb = np.full((Hp, Wp), np.inf); img = np.zeros((Hp, Wp, 3)); img[:] = bg
    for tr, col in items:
        col = np.array(col, float)
        n = np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]); ln = np.linalg.norm(n, axis=1); ln[ln == 0] = 1; n /= ln[:, None]
        n = np.where(((n @ d) > 0)[:, None], -n, n)
        sh = 0.30 + 0.45 * np.clip(n @ -d, 0, 1) + 0.35 * np.clip(n @ L, 0, 1)
        X = (tr @ r - cx) * sc + Wp / 2; Y = Hp / 2 - (tr @ u - cy) * sc; Z = tr @ d
        for i in range(len(tr)):
            x, y, z = X[i], Y[i], Z[i]
            x0, x1 = int(max(np.floor(x.min()), 0)), int(min(np.ceil(x.max()), Wp - 1))
            y0, y1 = int(max(np.floor(y.min()), 0)), int(min(np.ceil(y.max()), Hp - 1))
            if x1 < x0 or y1 < y0: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(den) < 1e-12: continue
            w0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
            w1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
            w2 = 1 - w0 - w1
            m = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9)
            if not m.any(): continue
            zz = w0 * z[0] + w1 * z[1] + w2 * z[2]
            sub = zb[y0:y1 + 1, x0:x1 + 1]; upd = m & (zz < sub); sub[upd] = zz[upd]
            img[y0:y1 + 1, x0:x1 + 1][upd] = np.clip(col * sh[i], 0, 255)
    im = Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS)
    def proj(p):
        p = np.array(p, float); return ((p @ r - cx) * sc + Wp / 2) / ss, (Hp / 2 - (p @ u - cy) * sc) / ss
    return im, proj

def scene(d_bar, section=False):
    k = K.build(d_bar); yt = k["yt"]; ZB, YB = K.ZB, K.YB
    giro = cq.importers.importStep(GIRO).val()
    nut = cq.importers.importStep(TUE).val(); hus = cq.importers.importStep(HUS).val()
    # tuerca: brida (z_s 0..12) contra la cara exterior del carro (x = X0+T), cuerpo hacia +X
    xf = K.X0 + K.T_CAR + 12
    nut = nut.transformGeometry(cq.Matrix([[0, 0, -1, xf], [0, 1, 0, yt], [1, 0, 0, ZB]]))
    hus = hus.transformGeometry(cq.Matrix([[0, 0, 1, K.X0 - 30], [0, 1, 0, yt], [-1, 0, 0, ZB]]))
    barra = K.cylx(YB, ZB, d_bar / 2, -85, K.X0 + K.T_CAR + 120).val()
    parts = [(giro, (120, 130, 150)), (barra, (222, 172, 60)), (k["carro"].val(), (34, 113, 179)), (k["axial"].val(), (30, 165, 150)),
             (k["collar1"].val(), (70, 70, 78)), (k["collar2"].val(), (70, 70, 78)), (nut, (196, 120, 50)), (hus, (185, 190, 200))]
    if section:
        half = cq.Workplane("XY").box(2000, 2000, 1000, centered=False).translate((-1000, -1000, ZB - 1000)).val()   # conserva z <= ZB
        nuevo = []
        for p, c in parts:
            if c in ((196, 120, 50), (185, 190, 200)):
                nuevo.append((p, c)); continue          # tuerca y husillo (roscas): se dejan enteros
            try:
                nuevo.append((p.intersect(half), c))
            except Exception:
                pass                      # pieza entera en la mitad retirada (p. ej. la guia)
        parts = nuevo
    out = [(tris(p, 0.6), c) for p, c in parts]
    return [(t, c) for t, c in out if len(t)], yt

def label(im, proj, items):
    dr = ImageDraw.Draw(im); f = ImageFont.truetype("arialbd.ttf", 30)
    for text, p3, (dx, dy) in items:
        x, y = proj(p3); tx, ty = x + dx, y + dy
        bb = dr.textbbox((tx, ty), text, font=f)
        w_, h_ = bb[2] - bb[0], bb[3] - bb[1]
        tx = min(max(tx, 14), im.size[0] - w_ - 14); ty = min(max(ty, 14), im.size[1] - h_ - 14)
        bb = dr.textbbox((tx, ty), text, font=f)
        dr.line([(x, y), (tx + (bb[2] - bb[0]) / 2, ty + (bb[3] - bb[1]) / 2)], fill=(20, 20, 20), width=3)
        dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(220, 30, 30))
        dr.rectangle([bb[0] - 8, bb[1] - 4, bb[2] + 8, bb[3] + 6], fill=(255, 255, 255), outline=(20, 20, 20), width=2)
        dr.text((tx, ty), text, font=f, fill=(10, 10, 10))

if __name__ == "__main__":
    ZB, YB = K.ZB, K.YB
    sheets = []
    for d_bar, section, direc, title in ((35, False, (-0.55, -0.45, -0.70), "Barra D35: vista general"),
                                          (35, True, (-0.20, -0.30, -1.0), "Barra D35: corte por el eje"),
                                          (50, True, (-0.20, -0.30, -1.0), "Barra D50: corte por el eje")):
        items, yt = scene(d_bar, section)
        im, pj = render(items, direc)
        X0, T = K.X0, K.T_CAR
        lab = [("1 Carcasa del giro (existe)", (0, 180, ZB), (-330, -120)),
               (f"2 Barra D{d_bar} (existe)", (-30, YB, ZB), (-340, 150)),
               ("3 CARRO (pieza nueva)", (X0 + 15, YB + 35, ZB), (-60, -200)),
               ("4 Axial + collar", (X0 + 6, YB - d_bar / 2 - 6, ZB), (-340, 230)),
               ("5 Tuerca Tr16x4 (existe)", (X0 + T + 25, yt + 14, ZB), (40, -190)),
               ("6 Husillo Tr16x4 (existe)", (X0 + 150, yt + 8, ZB), (-40, -290)),
               ]
        label(im, pj, lab); sheets.append((title, im))
    W, H = sheets[0][1].size
    out = Image.new("RGB", (W, 3 * H + 130), (255, 255, 255)); dr = ImageDraw.Draw(out)
    dr.text((20, 14), "Idea: carro portatuerca (medidas y distancias SUPUESTAS)", font=ImageFont.truetype("arialbd.ttf", 38), fill=(10, 10, 10))
    for i, (t, im) in enumerate(sheets):
        out.paste(im, (0, 70 + i * H)); dr.text((20, 80 + i * H), t, font=ImageFont.truetype("arialbd.ttf", 32), fill=(30, 30, 30))
    out.save(os.path.join(HERE, "211203-15-1027-R00--CarroAvance--idea.png")); print("ok")
