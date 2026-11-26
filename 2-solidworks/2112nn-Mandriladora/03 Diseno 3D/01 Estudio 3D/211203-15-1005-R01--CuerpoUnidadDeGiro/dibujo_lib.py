# Libreria minima de dibujo tecnico sobre matplotlib (hoja A2, 1er diedro, cajetin). Las vistas salen del solido real (HLR de OCC).
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Rectangle, Circle, Polygon
import cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir

plt.rcParams["hatch.linewidth"] = 0.35
plt.rcParams["font.family"] = "DejaVu Sans"
W, H = 594.0, 420.0           # A2 apaisado (mm)
LW_V, LW_T, LW_D = 1.15, 0.45, 0.4   # visible, fina, cota (pt)
V = cq.Vector


def cross(a, b):
    return tuple(np.cross(a, b))


class Sheet:
    def __init__(self):
        self.fig = plt.figure(figsize=(W / 25.4, H / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, W); self.ax.set_ylim(0, H); self.ax.axis("off")
        # marco: margen 10, izquierda 20
        self.ax.add_patch(Rectangle((20, 10), W - 30, H - 20, fill=False, lw=1.6, ec="k"))
        self.ax.add_patch(Rectangle((5, 5), W - 10, H - 10, fill=False, lw=0.4, ec="k"))
        for i in range(1, 6):   # marcas de centrado/zonas
            x = 20 + (W - 30) * i / 6
            self.ax.plot([x, x], [10, 14], "k", lw=0.5); self.ax.plot([x, x], [H - 14, H - 10], "k", lw=0.5)
        for j in range(1, 4):
            y = 10 + (H - 20) * j / 4
            self.ax.plot([20, 24], [y, y], "k", lw=0.5); self.ax.plot([W - 14, W - 10], [y, y], "k", lw=0.5)

    def text(self, x, y, s, size=8, ha="left", va="baseline", weight="normal", rot=0, color="k"):
        self.ax.text(x, y, s, fontsize=size, ha=ha, va=va, weight=weight, rotation=rot, color=color)

    def box(self, x, y, w, h, lw=0.6):
        self.ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=lw, ec="k"))

    def titleblock(self, d):
        """d: dict(titulo, codigo, escala, hoja, material, masa, fecha, dibujo, reviso, rev_texto, proyecto, nota)"""
        x0, y0, w, h = W - 10 - 190, 10, 190, 62
        a = self.ax
        self.box(x0, y0, w, h, 1.2)
        rows = [14, 14, 14, 10, 10]   # alturas de abajo hacia arriba
        a.plot([x0, x0 + w], [y0 + 10, y0 + 10], "k", lw=0.6)
        a.plot([x0, x0 + w], [y0 + 20, y0 + 20], "k", lw=0.6)
        a.plot([x0, x0 + w], [y0 + 34, y0 + 34], "k", lw=0.6)
        a.plot([x0, x0 + w], [y0 + 48, y0 + 48], "k", lw=0.6)
        a.plot([x0 + 110, x0 + 110], [y0, y0 + 34], "k", lw=0.6)
        a.plot([x0 + 150, x0 + 150], [y0, y0 + 20], "k", lw=0.6)
        a.plot([x0 + 70, x0 + 70], [y0 + 20, y0 + 34], "k", lw=0.6)
        self.text(x0 + 2, y0 + 55, d["proyecto"], 8, weight="bold")
        self.text(x0 + 2, y0 + 50.3, "IMT-211 CAD, CAE y Prototipado Rapido  |  Docente: Ing. Daniel Asturizaga", 6)
        self.text(x0 + 2, y0 + 41, "TITULO", 5.5, color="#444"); self.text(x0 + 2, y0 + 36, d["titulo"], 11, weight="bold")
        self.text(x0 + 2, y0 + 27.5, "CODIGO", 5.5, color="#444"); self.text(x0 + 2, y0 + 22.5, d["codigo"], 10, weight="bold")
        self.text(x0 + 72, y0 + 27.5, "MATERIAL / MASA", 5.5, color="#444"); self.text(x0 + 72, y0 + 22.5, d["material"], 7)
        self.text(x0 + 112, y0 + 27.5, "TOLERANCIA GENERAL / UNIDAD", 5.5, color="#444"); self.text(x0 + 112, y0 + 22.5, "ISO 2768-mK  |  mm", 7.5)
        self.text(x0 + 2, y0 + 14.5, "DIBUJO", 5.5, color="#444"); self.text(x0 + 2, y0 + 11.3, d["dibujo"], 6.5)
        self.text(x0 + 2, y0 + 4.5, "REVISO / APROBO", 5.5, color="#444"); self.text(x0 + 2, y0 + 1.3, d["reviso"], 6.5)
        self.text(x0 + 112, y0 + 14.5, "ESCALA", 5.5, color="#444"); self.text(x0 + 112, y0 + 11.0, d["escala"], 9, weight="bold")
        self.text(x0 + 112, y0 + 4.5, "FECHA", 5.5, color="#444"); self.text(x0 + 112, y0 + 1.3, d["fecha"], 7)
        self.text(x0 + 152, y0 + 14.5, "HOJA", 5.5, color="#444"); self.text(x0 + 152, y0 + 11.0, d["hoja"], 9, weight="bold")
        self.text(x0 + 152, y0 + 4.5, "PROYECCION", 5.5, color="#444"); self.text(x0 + 152, y0 + 1.3, "1er diedro (ISO E)", 6.5)
        # cuadro de revisiones
        rx, ry, rw = x0, y0 + h + 1, w
        self.box(rx, ry, rw, 16, 0.6)
        a.plot([rx, rx + rw], [ry + 5.5, ry + 5.5], "k", lw=0.4); a.plot([rx, rx + rw], [ry + 11, ry + 11], "k", lw=0.4)
        a.plot([rx + 12, rx + 12], [ry, ry + 16], "k", lw=0.4); a.plot([rx + 160, rx + 160], [ry, ry + 16], "k", lw=0.4)
        self.text(rx + 2, ry + 12.2, "REV", 5.5); self.text(rx + 14, ry + 12.2, "DESCRIPCION DEL CAMBIO", 5.5); self.text(rx + 162, ry + 12.2, "FECHA", 5.5)
        for i, (r, t, f) in enumerate(d["revs"]):
            yy = ry + 6.5 - i * 5.5
            self.text(rx + 2, yy, r, 6); self.text(rx + 14, yy, t, 6); self.text(rx + 162, yy, f, 6)

    def save(self, pdf, png=None):
        pdf.savefig(self.fig)
        if png:
            self.fig.savefig(png, dpi=96)
        plt.close(self.fig)


class View:
    """Vista con origen de papel (ox, oy) para el punto (0,0) del plano de vista y escala s (papel/modelo)."""

    def __init__(self, sheet, ox, oy, s, N, X, clip=None):
        self.sh, self.ax, self.ox, self.oy, self.s = sheet, sheet.ax, ox, oy, s
        self.N, self.X = tuple(N), tuple(X)
        self.Y = cross(self.N, self.X)
        self.clip = clip   # (xmin,xmax,ymin,ymax) en coordenadas de vista

    # --- transformaciones
    def uv(self, p):
        p = np.asarray(p, float)
        return float(p @ np.array(self.X)), float(p @ np.array(self.Y))

    def P(self, u, v):
        return self.ox + self.s * u, self.oy + self.s * v

    def _clip(self, art):
        if self.clip:
            u0, u1, v0, v1 = self.clip
            x0, y0 = self.P(u0, v0); x1, y1 = self.P(u1, v1)
            r = Rectangle((x0, y0), x1 - x0, y1 - y0, transform=self.ax.transData)
            art.set_clip_path(r)
        return art

    # --- geometria desde OCC
    def hlr(self, shape, hidden=False, lw=LW_V, color="k"):
        alg = HLRBRep_Algo(); alg.Add(shape.wrapped)
        alg.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*self.N), gp_Dir(*self.X)))); alg.Update(); alg.Hide()
        h = HLRBRep_HLRToShape(alg)
        groups = [(h.VCompound(), "-", lw, color), (h.Rg1LineVCompound(), "-", lw * 0.5, color), (h.OutLineVCompound(), "-", lw, color)]
        if hidden:
            groups += [(h.HCompound(), (0, (3, 2)), LW_T, "#666"), (h.OutLineHCompound(), (0, (3, 2)), LW_T, "#666")]
        for comp, ls, w, c in groups:
            try:
                if comp is None or comp.IsNull():
                    continue
                sh = cq.Shape.cast(comp)
            except Exception:
                continue
            for e in sh.Edges():
                n = max(3, int(e.Length() / 0.8))
                pts = np.array([[e.positionAt(t).x, e.positionAt(t).y] for t in np.linspace(0, 1, n)])
                xs = self.ox + self.s * pts[:, 0]; ys = self.oy + self.s * pts[:, 1]
                ln, = self.ax.plot(xs, ys, color=c, lw=w, ls=ls, solid_capstyle="round")
                self._clip(ln)

    def section(self, solid, origin, normal, hatch="/////", lw=1.5):
        """corta 'solid' con el plano (origin, normal) y rellena las caras de corte"""
        pl = cq.Face.makePlane(2000, 2000, basePnt=V(*origin), dir=V(*normal))
        sec = solid.intersect(pl)
        for f in sec.Faces():
            wires = [f.outerWire()] + list(f.innerWires())
            verts, codes = [], []
            for k, w in enumerate(wires):
                n = max(24, int(w.Length() / 0.8))
                pts = np.array([self.P(*self.uv(w.positionAt(t).toTuple())) for t in np.linspace(0, 1, n)])
                area = 0.5 * np.sum(pts[:-1, 0] * pts[1:, 1] - pts[1:, 0] * pts[:-1, 1])
                if (k == 0 and area < 0) or (k > 0 and area > 0):
                    pts = pts[::-1]
                verts += [tuple(p) for p in pts] + [tuple(pts[0])]
                codes += [Path.MOVETO] + [Path.LINETO] * (len(pts) - 1) + [Path.CLOSEPOLY]
            patch = PathPatch(Path(verts, codes), facecolor="none", edgecolor="k", hatch=hatch, lw=lw)
            self.ax.add_patch(patch)
            self._clip(patch)

    # --- primitivas en coordenadas de vista
    def line(self, p, q, lw=LW_T, ls="-", color="k"):
        a, b = self.P(*p), self.P(*q)
        ln, = self.ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw, ls=ls)
        self._clip(ln)

    def center_h(self, v, u0, u1):
        self.line((u0, v), (u1, v), lw=0.35, ls=(0, (10, 2, 1.5, 2)))

    def center_v(self, u, v0, v1):
        self.line((u, v0), (u, v1), lw=0.35, ls=(0, (10, 2, 1.5, 2)))

    def circle(self, cu, cv, r, lw=0.35, ls=(0, (10, 2, 1.5, 2))):
        x, y = self.P(cu, cv)
        c = Circle((x, y), r * self.s, fill=False, lw=lw, ec="k", ls=ls)
        self.ax.add_patch(c); self._clip(c)

    def tag(self, u, v, s, size=7, dx=0, dy=0, ha="center", va="center", box=False):
        x, y = self.P(u, v)
        t = self.ax.text(x + dx, y + dy, s, fontsize=size, ha=ha, va=va,
                         bbox=dict(boxstyle="circle,pad=0.25", fc="w", ec="k", lw=0.5) if box else None)
        return t

    # --- cotas (offsets en mm de papel)
    def _arrow(self, a, b):
        self.ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<|-|>", lw=LW_D, color="k", shrinkA=0, shrinkB=0, mutation_scale=7))

    def dim_h(self, u1, u2, v, off, text, extra=0.0, tsize=8):
        (x1, y), (x2, _) = self.P(u1, v), self.P(u2, v)
        yd = y + off
        sg = 1 if off >= 0 else -1
        for x in (x1, x2):
            self.ax.plot([x, x], [y + sg * 1.2, yd + sg * 2], "k", lw=LW_D)
        self._arrow((x1, yd), (x2, yd))
        self.ax.text((x1 + x2) / 2, yd + sg * 1.0, text, fontsize=tsize, ha="center", va="bottom" if sg > 0 else "top")

    def dim_v(self, v1, v2, u, off, text, tsize=8):
        (x, y1), (_, y2) = self.P(u, v1), self.P(u, v2)
        xd = x + off
        sg = 1 if off >= 0 else -1
        for y in (y1, y2):
            self.ax.plot([x + sg * 1.2, xd + sg * 2], [y, y], "k", lw=LW_D)
        self._arrow((xd, y1), (xd, y2))
        self.ax.text(xd - sg * 1.0, (y1 + y2) / 2, text, fontsize=tsize, ha="right" if sg > 0 else "left", va="center", rotation=90)

    def leader(self, u, v, text, dx, dy, tsize=7.5, ha="left"):
        x, y = self.P(u, v)
        self.ax.annotate(text, xy=(x, y), xytext=(x + dx, y + dy), fontsize=tsize, ha=ha, va="center",
                         arrowprops=dict(arrowstyle="-|>", lw=LW_D, color="k", shrinkA=0, shrinkB=0, mutation_scale=7,
                                         connectionstyle="arc3,rad=0"))

    def label(self, u, v, text, dy=0, size=10, weight="bold", ha="center"):
        x, y = self.P(u, v)
        self.ax.text(x, y + dy, text, fontsize=size, weight=weight, ha=ha, va="top")


def table(sheet, x, y, colw, rows, header=True, rowh=5.2, size=6.6, title=None, zebra=True):
    """tabla con esquina superior izquierda (x, y); rows = lista de listas de str"""
    a = sheet.ax
    if title:
        a.text(x, y + 2.0, title, fontsize=9, weight="bold", va="bottom")
    tw = sum(colw)
    for i, r in enumerate(rows):
        yy = y - (i + 1) * rowh
        if header and i == 0:
            a.add_patch(Rectangle((x, yy), tw, rowh, fc="#d9dee6", ec="k", lw=0.5))
        elif zebra and i % 2 == 0:
            a.add_patch(Rectangle((x, yy), tw, rowh, fc="#f2f4f7", ec="none"))
        xx = x
        for c, w in zip(r, colw):
            a.text(xx + 1.0, yy + rowh / 2, c, fontsize=size, va="center", weight="bold" if (header and i == 0) else "normal")
            xx += w
        a.plot([x, x + tw], [yy, yy], "k", lw=0.25)
    yb = y - len(rows) * rowh
    a.add_patch(Rectangle((x, yb), tw, len(rows) * rowh, fill=False, ec="k", lw=0.6))
    xx = x
    for w in colw[:-1]:
        xx += w
        a.plot([xx, xx], [yb, y], "k", lw=0.25)
    return yb
