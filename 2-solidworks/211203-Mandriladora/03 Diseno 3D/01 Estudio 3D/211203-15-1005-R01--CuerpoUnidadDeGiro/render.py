# Imagen de la carcasa con un rasterizador z-buffer minimo (numpy + pillow). Lee los _tmp_*.stl que deja verificar.py
import os, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    d = open(os.path.join(HERE, f"_tmp_{name}.stl"), "rb").read()
    n = struct.unpack("<I", d[80:84])[0]
    a = np.frombuffer(d[84:84 + 50 * n], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return a["v"].astype(np.float64)


def render(items, direction, W=900, H=700, bg=(246, 247, 249), light=(0.4, -0.5, 0.8), ss=2):
    d = np.array(direction, float); d /= np.linalg.norm(d)
    up = np.array([0, 0, 1.0])
    r = np.cross(d, up); r /= np.linalg.norm(r)
    u = np.cross(r, d)
    L = np.array(light, float); L /= np.linalg.norm(L)
    allv = np.concatenate([t for t, _ in items])
    pts = allv.reshape(-1, 3)
    px, py = pts @ r, pts @ u
    sc = min(W * ss * 0.92 / (px.max() - px.min()), H * ss * 0.92 / (py.max() - py.min()))
    cx, cy = (px.max() + px.min()) / 2, (py.max() + py.min()) / 2
    Wp, Hp = W * ss, H * ss
    zbuf = np.full((Hp, Wp), np.inf)
    img = np.zeros((Hp, Wp, 3)); img[:] = bg
    for tris, col in items:
        col = np.array(col, float)
        e1, e2 = tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]
        nrm = np.cross(e1, e2); ln = np.linalg.norm(nrm, axis=1); ln[ln == 0] = 1; nrm /= ln[:, None]
        facing = nrm @ d
        nrm = np.where((facing > 0)[:, None], -nrm, nrm)          # normal hacia el observador
        shade = 0.30 + 0.45 * np.clip(nrm @ -d, 0, 1) + 0.35 * np.clip(nrm @ L, 0, 1)
        X = (tris @ r - cx) * sc + Wp / 2
        Y = Hp / 2 - (tris @ u - cy) * sc
        Z = tris @ d
        for i in range(len(tris)):
            x, y, z = X[i], Y[i], Z[i]
            x0, x1 = int(max(np.floor(x.min()), 0)), int(min(np.ceil(x.max()), Wp - 1))
            y0, y1 = int(max(np.floor(y.min()), 0)), int(min(np.ceil(y.max()), Hp - 1))
            if x1 < x0 or y1 < y0:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(den) < 1e-12:
                continue
            w0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
            w1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
            w2 = 1 - w0 - w1
            m = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9)
            if not m.any():
                continue
            zz = w0 * z[0] + w1 * z[1] + w2 * z[2]
            sub = zbuf[y0:y1 + 1, x0:x1 + 1]
            upd = m & (zz < sub)
            sub[upd] = zz[upd]
            img[y0:y1 + 1, x0:x1 + 1][upd] = np.clip(col * shade[i], 0, 255)
    im = Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS)
    return im


def shift(t, dx=0, dy=0, dz=0):
    return t + np.array([dx, dy, dz])


A, B, base = load("A"), load("B"), load("base")
lin, mot = load("linterna"), load("motor")
AL, AL2, ST = (176, 190, 208), (140, 165, 200), (96, 98, 108)
LI, MO = (60, 120, 205), (40, 130, 70)

panels = []
panels.append(("Conjunto: carcasa 1005 + linterna 1024 + motor WEG + base 1025",
               render([(base, ST), (A, AL), (B, AL2), (lin, LI), (mot, MO)], (0.55, 0.75, -0.42))))
panels.append(("Carcasa 1005 R01 (lado +X, tapones y cara superior)",
               render([(A, AL), (B, AL2)], (-0.55, -0.60, -0.58), light=(-0.3, 0.5, 0.8))))
panels.append(("Mitad A (Y<0) vista desde la junta",
               render([(A, AL)], (0.0, -1.0, -0.12), light=(0.2, 0.0, 0.9))))
panels.append(("Mitad B (Y>0) vista desde la junta",
               render([(B, AL2)], (0.0, 1.0, -0.12), light=(0.2, 0.0, 0.9))))
# la vista desde la junta de A mira hacia +Y -> mira la cara Y=0 de A (A esta en Y<0): direccion de observacion +Y
panels[2] = ("Mitad A (Y<0) vista desde la junta", render([(A, AL)], (0.0, -1.0, -0.12), light=(0.2, 0.0, 0.9)))
panels[3] = ("Mitad B (Y>0) vista desde la junta", render([(B, AL2)], (0.0, 1.0, -0.12), light=(0.2, 0.0, 0.9)))

W, H = 900, 700
sheet = Image.new("RGB", (2 * W, 2 * H + 60), (255, 255, 255))
dr = ImageDraw.Draw(sheet)
try:
    f = ImageFont.truetype("arial.ttf", 22); fs = ImageFont.truetype("arial.ttf", 30)
except Exception:
    f = fs = ImageFont.load_default()
dr.text((20, 14), "211203-15-1005 R01 CuerpoUnidadDeGiro - carcasa partida (Al 6061-T6, propuesta) - CadQuery", font=fs, fill=(20, 20, 20))
for i, (t, im) in enumerate(panels):
    ox, oy = (i % 2) * W, 60 + (i // 2) * H
    sheet.paste(im, (ox, oy))
    dr.text((ox + 14, oy + 10), t, font=f, fill=(30, 30, 30))
sheet.save(os.path.join(HERE, "211203-15-1005-R01--CuerpoUnidadDeGiro--vistas.png"))
print("ok")
