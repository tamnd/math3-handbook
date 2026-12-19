"""G2, Chapter 11, fig:pdh-modular. The tiling of the half-plane by the triangle Delta and its reflections.

Delta has the vertices i, omega = e^{i pi/3} and infinity. A tile is a triple of vertices (a point of the half-plane,
a real number or infinity); its neighbours are its images under the reflections in its own sides: the reflection
z -> 2a - conj(z) in a vertical side Re z = a, and the inversion z -> c + r^2 / conj(z - c) in a semicircle with the
centre c and the radius r. The search stops at the tiles that are smaller than about a line width. The program checks
that s2 s1 (z) = z + 1 and s3 s1 (z) = -1/z, that every tile has the angles pi/2, pi/3 and 0, and that the tiles fill
the strip -3/2 < Re z < 3/2 above y = 0.3 without overlap (each sample point lies in exactly one tile).
"""

import cmath
import math
from collections import deque

import numpy as np

from mhb.figlib import FULL, figure
from hypkit import half_arc

INF = None
OMEGA = cmath.exp(1j * math.pi / 3)
DELTA = (1j, OMEGA, INF)


def s1(z):
    return -z.conjugate()


def s2(z):
    return 1 - z.conjugate()


def s3(z):
    return 1 / z.conjugate()


for z in (0.3 + 0.7j, -1.2 + 2j):
    assert abs(s2(s1(z)) - (z + 1)) < 1e-12 and abs(s3(s1(z)) + 1 / z) < 1e-12


def side(a, b):
    """The side through a and b as ("v", x) or ("c", centre, radius)."""
    if a is INF:
        return ("v", b.real)
    if b is INF:
        return ("v", a.real)
    if abs(a.real - b.real) < 1e-12:
        return ("v", a.real)
    x = (abs(b) ** 2 - abs(a) ** 2) / (2 * (b.real - a.real))
    return ("c", x, abs(a - x))


def reflect(s, z):
    if s[0] == "v":
        return INF if z is INF else 2 * s[1] - z.conjugate()
    _, c, r = s
    if z is INF:
        return complex(c)
    if abs(z - c) < 1e-12:
        return INF
    return c + r * r / (z - c).conjugate()


def key(t):
    return tuple(sorted((math.inf, math.inf) if v is INF else (round(v.real, 7), round(v.imag, 7)) for v in t))


def size(t):
    fin = [v for v in t if v is not INF]
    return 10.0 if len(fin) < 3 else max(abs(a - b) for a in fin for b in fin)


X0, X1, Y1 = -1.5, 1.5, 1.75
TILES, seen, queue = [], {key(DELTA)}, deque([DELTA])
while queue:
    t = queue.popleft()
    TILES.append(t)
    for k in range(3):
        s = side(t[k], t[(k + 1) % 3])
        u = tuple(reflect(s, v) for v in t)
        fin = [v.real for v in u if v is not INF]
        if key(u) in seen or size(u) < 0.07 or min(fin) > X1 + 0.5 or max(fin) < X0 - 0.5:
            continue
        seen.add(key(u))
        queue.append(u)


def angles(t):
    out = []
    for k in range(3):
        v, a, b = t[k], t[k - 1], t[(k + 1) % 3]
        if v is INF or v.imag < 1e-9:
            out.append(0.0)
            continue
        d = []
        for w in (a, b):
            d.append(1j if w is INF else half_arc(v, w, 2000)[1] - v)
        out.append(abs(cmath.phase(d[0] / d[1])))
    return sorted(out)


for t in TILES[:200]:
    assert np.allclose(angles(t), [0, math.pi / 3, math.pi / 2], atol=3e-3), angles(t)


def inside(t, z):
    """Whether z lies inside the tile: on the side of each side line where the third vertex lies (a point high
    above stands for the vertex infinity, which is never opposite a vertical side)."""
    for k in range(3):
        s = side(t[k], t[(k + 1) % 3])
        w = t[(k + 2) % 3]
        if w is INF:
            w = complex(s[1], 1e6)
        f = (lambda q: q.real - s[1]) if s[0] == "v" else (lambda q: abs(q - s[1]) - s[2])
        if f(z) * f(w) <= 0:
            return False
    return True


rng = np.random.default_rng(3)
for _ in range(300):
    z = complex(rng.uniform(X0 + 0.01, X1 - 0.01), rng.uniform(0.3, Y1))
    assert sum(inside(t, z) for t in TILES) == 1


def edge(a, b):
    if a is INF or b is INF:
        x = (b if a is INF else a)
        return [(x.real, x.imag), (x.real, Y1)]
    return [(p.real, p.imag) for p in half_arc(a, b, max(4, int(abs(a - b) * 60)))]


EDGES = {}
for t in TILES:
    for k in range(3):
        a, b = t[k], t[(k + 1) % 3]
        EDGES.setdefault(tuple(sorted([key((a,)), key((b,))])), (a, b))

DELTA_REGION = edge(1j, OMEGA) + [(0.5, Y1), (0, Y1)]

ALT = ("The upper half-plane, cut into curved triangles by vertical lines at the multiples of 1/2 and by semicircles "
       "on the axis that get smaller and smaller toward it. The triangle above the unit semicircle between "
       "Re z = 0 and Re z = 1/2 is shaded in colour. Each triangle has one vertex at infinity or on the axis.")


@figure("g2-pdh-modular", size=(4.6, 2.7), alt=ALT)
def modular(c):
    c.view(X0, X1, -0.02, Y1)
    c.region(DELTA_REGION, color="accent")
    for a, b in EDGES.values():
        c.path(edge(a, b), color="ink", width=0.45)
    c.segment((X0, 0), (X1, 0), color="ink", width=0.9)
    # The arcs of the tiling run under the labels of i and omega, so the labels get a halo.
    for q, name, pos in (((0, 1), "i", "below left"), ((OMEGA.real, OMEGA.imag), r"\omega", "below right")):
        c.point(q)
        c.label(q, name, pos=pos, size="footnotesize", halo=True)
    c.label((0.25, 1.45), r"\Delta", pos="center")
    for x in (-1, 0, 1):
        c.label((x, 0), str(x), pos="below", size="footnotesize")
