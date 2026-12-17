"""G3, Chapter 10, fig:ggb-descartes.

Descartes's theorem on two solids (thm:ggb-descartes). (a) A cube with the three squares at one corner marked. (b) The
three squares laid flat around the corner: the gap is the angle defect pi/2. (c) A regular icosahedron with the five
triangles at one corner marked. (d) The five triangles laid flat: the gap is pi/3. The 8 defects of the cube and the 12
of the icosahedron add up to 4 pi.

The method: the program builds both solids, takes the faces at each vertex, computes each defect as 2 pi minus the
angles of the faces there, and checks that the defects are pi/2 and pi/3 and add up to 4 pi.
"""

import itertools
import math

import numpy as np

from g3kit import Scene
from mhb.figlib import FULL, figure

CUBE_V = np.array(list(itertools.product((-1.0, 1.0), repeat=3)))
CUBE_F = []
for axis in range(3):
    for sign in (-1.0, 1.0):
        idx = [i for i, p in enumerate(CUBE_V) if p[axis] == sign]
        c = CUBE_V[idx].mean(axis=0)
        e1 = CUBE_V[idx[0]] - c
        e2 = np.cross(c, e1)
        idx.sort(key=lambda i: math.atan2((CUBE_V[i] - c) @ e2, (CUBE_V[i] - c) @ e1))
        CUBE_F.append(idx)

PHI = (1 + math.sqrt(5)) / 2
ICO_V = np.array([p for a in (-1.0, 1.0) for b in (-PHI, PHI)
                  for p in ((0.0, a, b), (a, b, 0.0), (b, 0.0, a))])
ICO_F = []
for t in itertools.combinations(range(12), 3):
    if all(abs(np.linalg.norm(ICO_V[i] - ICO_V[j]) - 2) < 1e-9 for i, j in itertools.combinations(t, 2)):
        t = list(t)
        q = ICO_V[t]
        if np.cross(q[1] - q[0], q[2] - q[0]) @ q.mean(axis=0) < 0:
            t[1], t[2] = t[2], t[1]
        ICO_F.append(t)
assert len(ICO_F) == 20


def defect(V, F, v):
    total = 0.0
    for f in F:
        if v in f:
            k = f.index(v)
            a, b = V[f[k - 1]] - V[v], V[f[(k + 1) % len(f)]] - V[v]
            total += math.acos(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
    return 2 * math.pi - total


for V, F, d in ((CUBE_V, CUBE_F, math.pi / 2), (ICO_V, ICO_F, math.pi / 3)):
    ds = [defect(V, F, v) for v in range(len(V))]
    assert all(abs(x - d) < 1e-9 for x in ds) and abs(sum(ds) - 4 * math.pi) < 1e-9

ALT = ("Four panels. (a) A cube with the three squares at its front top corner shaded. (b) Three squares laid flat "
       "around one point, with a gap of a right angle, marked pi/2. (c) An icosahedron with the five triangles at one "
       "corner shaded. (d) Five equilateral triangles laid flat around one point, with a gap of 60 degrees, marked "
       "pi/3.")


def solid(ax, V, F, corner):
    s = Scene(ax)
    from mhb.figlib.tikz import tint
    for f in F:
        q = V[f]
        n = np.cross(q[1] - q[0], q[2] - q[0])
        n = n / np.linalg.norm(n)
        if n @ ax.camera.eye <= 1e-9:
            continue
        light = abs(n @ s.light)
        mark = corner in f
        fill = tint("accent", (0.75 if mark else 0.95) - 0.25 * light)
        s.items.append((s.depth(q.mean(axis=0)), "face", (q, fill, "ink", 0.6, None)))
    s.draw()
    ax.point(V[corner], color="ink")


def net(ax, sides, gap_label):
    """Five or three regular polygons with `sides` sides at the origin, laid flat with the gap centred downward."""
    m = 3 if sides == 4 else 5
    inner = math.pi * (sides - 2) / sides
    gap = 2 * math.pi - m * inner
    start = -math.pi / 2 + gap / 2
    for k in range(m):
        a0 = start + k * inner
        pts = [np.zeros(2)]
        d = np.array([math.cos(a0), math.sin(a0)])
        p = np.zeros(2)
        for j in range(sides - 1):
            p = p + d
            pts.append(p)
            ang = math.atan2(d[1], d[0]) + (math.pi - inner)
            d = np.array([math.cos(ang), math.sin(ang)])
        ax.region([tuple(q) for q in pts], color="accent", k=0.55, edge="ink", width=0.6)
    ax.arc((0, 0), 0.45, math.degrees(start - gap), math.degrees(start), color="ink", width=0.6)
    ax.label((0, -0.45), gap_label, pos="below")
    ax.point((0, 0), color="ink")


@figure("g3-ggb-descartes", size=(FULL, 1.7), panels=4, ratios=(1.0, 1.0, 1.0, 1.0), view=(-55, 25), share=False, alt=ALT)
def descartes(a, b, c, d):
    corner = int(np.argmax(CUBE_V @ a.camera.eye))
    solid(a, CUBE_V, CUBE_F, corner)
    b.camera = None
    net(b, 4, r"\frac{\pi}{2}")
    corner = int(np.argmax(ICO_V @ c.camera.eye))
    solid(c, ICO_V, ICO_F, corner)
    d.camera = None
    net(d, 3, r"\frac{\pi}{3}")
