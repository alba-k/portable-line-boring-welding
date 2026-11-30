# Imagenes de presentacion de la carcasa del avance 1022 + brida 1011 (rasterizador z-buffer numpy + pillow).
# Uso: python -I render_avance.py <carpeta_scratch>   (carpeta con r01.json, inner.py y parts\*.step para mostrar el interior)
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
SC = sys.argv[1]
sys.path.insert(0, SC)
sys.path.insert(0, HERE)
from inner import inner, load              # noqa: E402
import carcasa_avance as C                  # noqa: E402


def tris(shape, tol=0.35, ang=0.35):
    v, t = shape.tessellate(tol, ang)
    v = np.array([[p.x, p.y, p.z] for p in v], float)
    return v[np.array(t)]


def render(items, direction, W=900, H=700, bg=(246, 247, 249), light=(0.4, -0.5, 0.8), ss=2, up=(0, 0, 1.0), clip=None):
    d = np.array(direction, float)
    d /= np.linalg.norm(d)
    up = np.array(up, float)
    r = np.cross(d, up)
    r /= np.linalg.norm(r)
    u = np.cross(r, d)
    L = np.array(light, float)
    L /= np.linalg.norm(L)
    pts = np.concatenate([t for t, _ in items]).reshape(-1, 3)
    px, py = pts @ r, pts @ u
    sc = min(W * ss * 0.92 / (px.max() - px.min()), H * ss * 0.92 / (py.max() - py.min()))
    cx, cy = (px.max() + px.min()) / 2, (py.max() + py.min()) / 2
    Wp, Hp = W * ss, H * ss
    zbuf = np.full((Hp, Wp), np.inf)
    img = np.zeros((Hp, Wp, 3))
    img[:] = bg
    for tr, col in items:
        col = np.array(col, float)
        e1, e2 = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]
        nrm = np.cross(e1, e2)
        ln = np.linalg.norm(nrm, axis=1)
        ln[ln == 0] = 1
        nrm /= ln[:, None]
        nrm = np.where(((nrm @ d) > 0)[:, None], -nrm, nrm)
        shade = 0.30 + 0.45 * np.clip(nrm @ -d, 0, 1) + 0.35 * np.clip(nrm @ L, 0, 1)
        X = (tr @ r - cx) * sc + Wp / 2
        Y = Hp / 2 - (tr @ u - cy) * sc
        Z = tr @ d
        for i in range(len(tr)):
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
    return Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS)


AZ_A, AZ_B, ALU = (34, 113, 179), (52, 133, 199), (190, 196, 203)
A, B, BR = tris(C.parte_a.val()), tris(C.parte_b.val()), tris(C.brida.val())

# piezas internas (reales) para el corte
parts = inner()
mm = cq.Matrix([[-1, 0, 0, -212.16], [0, 1, 0, C.YW - 11.55], [0, 0, -1, C.ZW + 29.45]])
col_by = [("SinfinAvance", (196, 150, 70)), ("CoronaAvance", (214, 178, 60)), ("EjeCoronaAvance", (120, 124, 132)),
          ("TapaSinfinAvance", (150, 160, 175)), ("Rodamiento", (225, 225, 230)), ("Acople", (60, 60, 66)),
          ("Tuerca", (120, 124, 132)), ("Arandela", (120, 124, 132)), ("Chaveta", (90, 90, 96)), ("Tornillo", (40, 40, 44)),
          ("Reten", (30, 30, 34))]
inner_items = []
mot_items = []
for k, s in parts.items():
    seg = k.split("/")[-1]
    if "MotorPaso" in seg:
        from inner import load as L2
        mot_items.append((tris(L2("MotorPaso--CS-M22313WP--Leadshine.step").transformGeometry(mm), 0.6), (70, 74, 82)))
        continue
    c = next((cc for n, cc in col_by if n in seg), (150, 150, 150))
    inner_items.append((tris(s, 0.5), c))

W, H = 1000, 720
UP = (0, 1, 0)
panels = [
    ("Carcasa 1022 (A + B) y brida 1011, con el motor Leadshine",
     render([(A, AZ_A), (B, AZ_B), (BR, ALU)] + mot_items, (0.70, -0.45, -0.55), W, H, light=(-0.5, 0.6, 0.6), up=UP)),
    ("Corte: Parte B + piezas internas (Parte A quitada)",
     render([(B, AZ_B), (BR, ALU)] + inner_items + mot_items, (0.30, -0.55, -0.80), W, H, light=(-0.3, 0.5, 0.8), up=UP)),
    ("Parte A, cara de junta (mirando hacia +Z)",
     render([(A, AZ_A)], (0.12, -0.10, 1.0), W, H, light=(-0.2, 0.3, -0.9), up=UP)),
    ("Parte B, cara de junta (mirando hacia -Z)",
     render([(B, AZ_B)], (0.12, -0.10, -1.0), W, H, light=(-0.2, 0.3, 0.9), up=UP)),
]
sheet = Image.new("RGB", (2 * W, 2 * H + 70), (255, 255, 255))
dr = ImageDraw.Draw(sheet)
try:
    f = ImageFont.truetype("arial.ttf", 24)
    fs = ImageFont.truetype("arial.ttf", 32)
except Exception:
    f = fs = ImageFont.load_default()
dr.text((20, 16), "CarcasaAvance prismatica (partida A/B, base plana) + brida del motor - aluminio fundido, RAL 5015", font=fs, fill=(20, 20, 20))
for i, (t, im) in enumerate(panels):
    ox, oy = (i % 2) * W, 70 + (i // 2) * H
    sheet.paste(im, (ox, oy))
    dr.text((ox + 14, oy + 10), t, font=f, fill=(30, 30, 30))
sheet.save(os.path.join(HERE, "211203-15-1022-R00--CarcasaAvance--vistas--prisma.png"))
print("ok")
