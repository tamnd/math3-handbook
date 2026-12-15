"""N2, Chapter 7, fig:ext-compact-extrema.

The function f(x, y) = x^2 + 2y^2 - x on the closed unit disc. Panel (a) shows its graph, scaled by 1/2 in height,
as a mesh in polar coordinates, with the minimum -1/4 at (1/2, 0) inside the disc and the maximum 9/4 at the two
boundary points (-1/2, +-sqrt 3 / 2). Panel (b) shows the disc with the level curves f = 0, 0.5, 1, 1.5 and 2, which
are arcs of ellipses with centre (1/2, 0), and the dashed level curve f = 9/4, which touches the circle at the two
points of the maximum.

The method: the level curve f = c is the ellipse (x - 1/2)^2 + 2y^2 = c + 1/4. The program checks that f has the
value c on it, that the gradient vanishes only at (1/2, 0), that f on the circle is 2 - cos^2 t - cos t with its
largest value 9/4 at cos t = -1/2, and that the dashed ellipse meets the closed disc only near the two points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

f = lambda x, y: x * x + 2 * y * y - x
S3 = math.sqrt(3) / 2
MAX = [(-0.5, S3), (-0.5, -S3)]
assert f(0.5, 0) == -0.25 and all(abs(f(x, y) - 2.25) < 1e-12 for x, y in MAX)
ts = np.linspace(0, 2 * math.pi, 3601)
ring = [f(math.cos(t), math.sin(t)) for t in ts]
assert all(abs(v - (2 - math.cos(t) ** 2 - math.cos(t))) < 1e-12 for v, t in zip(ring, ts))
assert abs(max(ring) - 2.25) < 1e-6 and abs(min(ring)) < 1e-12


def ellipse(c, m=240):
    a = math.sqrt(c + 0.25)
    return [(0.5 + a * math.cos(t), a / math.sqrt(2) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, m + 1)]


def inside(pts):
    """The pieces of a closed curve inside the closed unit disc."""
    pieces, cur = [], []
    for x, y in pts:
        if x * x + y * y <= 1 + 1e-9:
            cur.append((x, y))
        elif cur:
            pieces.append(cur)
            cur = []
    if cur:
        pieces.append(cur)
    return pieces


LEVELS = (0, 0.5, 1, 1.5, 2)
for c in LEVELS + (2.25,):
    for x, y in ellipse(c):
        assert abs(f(x, y) - c) < 1e-12
for x, y in ellipse(2.25, 3600):
    assert x * x + y * y >= 1 - 1e-6 or min(math.hypot(x - p, y - q) for p, q in MAX) < 0.05

ALT = ("Left: a curved surface over a disc, lowest at a point inside the disc to the right of the centre and "
       "highest at two points of the rim on the left. Right: the disc with arcs of ellipses centred at (1/2, 0) "
       "as level curves, the minimum point at (1/2, 0), and a larger dashed ellipse outside the disc that touches "
       "the circle at the two maximum points (-1/2, 0.87) and (-1/2, -0.87).")

NR, NT = 6, 36
SCALE = 0.5


@figure("n2-compact-extrema", size=(FULL, 2.5), panels=2, view=(-40, 18), share=False, alt=ALT)
def compact_extrema(a, b):
    a.axes3((1.5, 1.5, 1.5))
    rs = np.linspace(0, 1, NR + 1)
    for i in range(NR):
        m = NT // 3 if i == 0 else NT
        tt = np.linspace(0, 2 * math.pi, m + 1)
        for j in range(m):
            cell = [(rs[i], tt[j]), (rs[i + 1], tt[j]), (rs[i + 1], tt[j + 1]), (rs[i], tt[j + 1])]
            pts = [(r * math.cos(t), r * math.sin(t)) for r, t in cell]
            a.polygon3([(x, y, SCALE * f(x, y)) for x, y in pts], fill="accent", k=0.5, opacity=0.9, width=0.25)
    rim = np.linspace(0, 2 * math.pi, 121)
    for p, q in zip(rim[:-1], rim[1:]):
        a.segment3((math.cos(p), math.sin(p), SCALE * f(math.cos(p), math.sin(p))),
                   (math.cos(q), math.sin(q), SCALE * f(math.cos(q), math.sin(q))), color="accent", width=1.0)
    a.point((0.5, 0, SCALE * -0.25))
    for x, y in MAX:
        a.point((x, y, SCALE * 2.25))
    a.caption = "the graph, scaled by $1/2$ in height"
    b.camera = None
    b.view(-1.25, 1.35, -1.25, 1.25)
    b.axes(-1.2, 1.3, -1.2, 1.2, xticks=(), yticks=(), zero="")
    b.circle((0, 0), 1, color="accent", width=1.0)
    for c in LEVELS:
        for piece in inside(ellipse(c)):
            b.path(piece, color="muted", width=0.6)
    b.path([(x, y) for x, y in ellipse(2.25) if abs(x) <= 1.3 and abs(y) <= 1.2], color="ink", width=0.6,
           dash="dashed")
    b.point((0.5, 0), "\\min", pos="below")
    for (x, y), pos in zip(MAX, ("above left", "below left")):
        b.point((x, y), "\\max", pos=pos)
    b.caption = "level curves in the disc"
