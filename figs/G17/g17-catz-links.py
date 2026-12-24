"""G17, Chapter 9, fig:catz-links.

A square with opposite sides glued, a corner of a cube and two of the seven triangles with the sides x_i, x_(i+1),
x_(i+3), each with the link of a vertex below it. The program builds the third link from the seven words and checks
that its shortest loops have six edges.
"""

import cmath
import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

UP, LOW = 1.45, -1.3
R = 1.0                       # a loop of length 2 pi is drawn as a circle of this radius

# the link of the seven triangles: (j, 1) is the end of x_j and (j, 0) its start
EDGES = set()
for i in range(7):
    w = [i, (i + 1) % 7, (i + 3) % 7]
    for k in range(3):
        EDGES.add(((w[k], 1), (w[(k + 1) % 3], 0)))
assert len(EDGES) == 21
NEAR = {}
for u, v in EDGES:
    NEAR.setdefault(u, []).append(v)
    NEAR.setdefault(v, []).append(u)
assert len(NEAR) == 14 and all(len(v) == 3 for v in NEAR.values())
# a loop through all 14 vertices: x_j+ to x_(j+1)- to x_(j-1)+
ORDER = []
for k in range(7):
    ORDER += [(-k % 7, 1), ((1 - k) % 7, 0)]
assert len(set(ORDER)) == 14 and all(ORDER[(k + 1) % 14] in NEAR[ORDER[k]] for k in range(14))


def loops(n):
    # the injective loops with n edges
    out = []

    def go(way):
        if len(way) == n:
            if way[0] in NEAR[way[-1]]:
                out.append(way)
            return
        for v in NEAR[way[-1]]:
            if v not in way:
                go(way + [v])
    for v in sorted(NEAR):
        go([v])
    return out


assert not loops(4) and loops(6)
PLACE = {v: R * 1.12 * cmath.exp(1j * math.radians(90 - 360 * k / 14)) for k, v in enumerate(ORDER)}
SIX = min(loops(6), key=lambda w: (-sum(abs(PLACE[w[i]] - PLACE[w[i - 1]]) for i in range(6)), w))
ALT = ("Three pictures with a graph below each. (a) A square with the sides a, b, a, b and arrows. Below it a circle "
       "with four vertices. (b) Three squares at a corner of a cube, and below them a smaller circle with three "
       "vertices. (c) Two triangles with a common side and with arrows on their sides. Below them a graph with 14 "
       "vertices on a circle, each joined to three others. A loop with six edges is coloured.")


def xy(pts, up=0.0):
    return [(z.real, z.imag + up) for z in pts]


def side(panel, z, w, name, pos):
    # an oriented edge with an arrow in the middle
    panel.path(xy([z, w], UP), color="ink", width=1.1)
    panel.path(xy([z, z + 0.57 * (w - z)], UP), color="ink", width=1.1, arrow="->")
    m = (z + w) / 2
    panel.label((m.real, m.imag + UP), name, pos=pos, gap=4)


@figure("g17-catz-links", size=(FULL, 3.3), panels=3, share=True, alt=ALT)
def links(a, b, c):
    for panel in (a, b, c):
        panel.view(-1.5, 1.5, -2.65, 2.65)
    # (a)
    s = 0.85
    q = [complex(-s, -s), complex(s, -s), complex(s, s), complex(-s, s)]
    a.path(xy(q, UP), color=None, closed=True, fill=tint("muted", 0.88))
    side(a, q[0], q[1], "a", "below")
    side(a, q[3], q[2], "a", "above")
    side(a, q[0], q[3], "b", "left")
    side(a, q[1], q[2], "b", "right")
    for z in q:
        a.point((z.real, z.imag + UP), r=1.8)
    a.circle((0, LOW), R, color="accent", width=1.5)
    for t, name, pos in ((0, "a^-", "right"), (90, "b^-", "above"), (180, "a^+", "left"), (270, "b^+", "below")):
        z = R * cmath.exp(1j * math.radians(t))
        a.point((z.real, z.imag + LOW), name, pos=pos, r=1.8)
    # (b)
    e = [1.05 * cmath.exp(1j * math.radians(t)) for t in (90, 210, 330)]
    for i in range(3):
        u, v = e[i], e[(i + 1) % 3]
        b.path(xy([0j, u, u + v, v], UP), color="ink", width=1.1, closed=True, fill=tint("muted", 0.88 - 0.06 * i))
        t0, t1 = (90, 210, 330)[i], (90, 210, 330)[i] + 120
        arc = [0.3 * cmath.exp(1j * math.radians(t0 + (t1 - t0) * k / 20)) for k in range(21)]
        b.path(xy(arc, UP), color="accent", width=1.5)
    b.point((0, UP), r=1.8)
    b.circle((0, LOW), 0.75 * R, color="accent", width=1.5)
    for t in (90, 210, 330):
        z = 0.75 * R * cmath.exp(1j * math.radians(t))
        b.point((z.real, z.imag + LOW), r=1.8)
    b.label((0, LOW), r"\frac{3\pi}{2}", pos="center", color="accent")
    # (c) the words x_0 x_1 x_3 and x_1 x_2 x_4 with the common side x_1
    h = 1.4
    B, C = complex(0, -h / 2), complex(0, h / 2)
    A, D = complex(-h * math.sqrt(3) / 2, 0), complex(h * math.sqrt(3) / 2, 0)
    c.path(xy([A, B, D, C], UP), color=None, closed=True, fill=tint("muted", 0.88))
    side(c, A, B, "x_0", "below left")
    side(c, B, C, "x_1", "right")
    side(c, C, A, "x_3", "above left")
    side(c, C, D, "x_2", "above right")
    side(c, D, B, "x_4", "below right")
    for z in (A, B, C, D):
        c.point((z.real, z.imag + UP), r=1.8)
    for u, v in sorted(EDGES):
        c.path(xy([PLACE[u], PLACE[v]], LOW), color="muted", width=0.7)
    c.path(xy([PLACE[v] for v in SIX], LOW), color="accent", width=1.7, closed=True)
    for v, z in PLACE.items():
        c.point((z.real, z.imag + LOW), hollow=v[1] == 0, r=1.9)
    a.caption = "a torus"
    b.caption = "a corner of a cube"
    c.caption = "seven triangles"
