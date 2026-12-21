"""G5, Chapter 12, fig:lef-simplicial-approximation. A simplicial approximation of z -> z^2.

The boundary S of a triangle is identified with the circle so that each edge runs at constant speed over a third of a
turn; the vertex at the angle t (in turns) is drawn at the screen angle 90 + 360 t degrees. (a) The subdivision
Sd S, with the vertices k = 0, ..., 5 at the angles k/6: the even ones are the corners of the triangle and the odd
ones the midpoints of its edges. The edge from k to k + 1 is coloured by its image under g, the edge from k mod 3
to k + 1 mod 3. (b) The triangle S with the vertices 0, 1, 2 at the angles 0, 1/3, 2/3, its edges in the same
colours; an arrow on each edge shows the direction. The program checks the star condition f(St k) in St g(k) for
f(t) = 2t on sampled angles, and that each edge of S is covered twice in the same direction, so deg g = 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def circ_in(t, a, b):
    """t lies in the open arc of angles from a to b (in turns, b - a < 1)."""
    return 0 < (t - a) % 1 < (b - a)


g = {k: k % 3 for k in range(6)}
for k in range(6):
    for s in np.linspace(0, 1, 401)[1:-1]:
        t = (k - 1) / 6 + s * 2 / 6
        w = g[k]
        assert circ_in((2 * t) % 1, (w - 1) / 3, (w + 1) / 3)
cover = {}
for k in range(6):
    a, b = g[k], g[(k + 1) % 6]
    assert (b - a) % 3 == 1
    cover[a] = cover.get(a, 0) + 1
assert cover == {0: 2, 1: 2, 2: 2}

CORNERS = [np.array([math.cos(math.radians(90 + 120 * j)), math.sin(math.radians(90 + 120 * j))]) for j in range(3)]


def pos(t):
    """The point of the triangle at the angle t, with each edge a third of a turn at constant speed."""
    t = t % 1
    j = int(3 * t) % 3
    s = 3 * t - j
    return (1 - s) * CORNERS[j] + s * CORNERS[(j + 1) % 3]


COL = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dotted"]

ALT = ("Two triangles. Left: a triangle whose corners and edge midpoints are the six vertices 0 to 5; its six "
       "edges are coloured in three colours, in the order of the colours of the right triangle, twice round. Right: "
       "a triangle with corners 0, 1, 2 whose three edges have those three colours, each with an arrow.")


def edge(ax, p, q, col, dash):
    ax.segment(p, q, color=col, width=1.4, dash=dash)
    m, d = 0.5 * (p + q), (q - p) / np.linalg.norm(q - p)
    ax.arrow(m - 0.09 * d, m + 0.09 * d, color=col, width=1.0)


@figure("g5-lef-simplicial-approximation", size=(FULL * 0.9, 1.9), panels=2, alt=ALT)
def plot(a, b):
    for k in range(6):
        p, q = pos(k / 6), pos((k + 1) / 6)
        edge(a, p, q, COL[g[k]], DASH[g[k]])
    for k in range(6):
        p = pos(k / 6)
        a.point(p, r=1.9)
        a.label(p, str(k), pos=math.degrees(math.atan2(p[1], p[0])), size="footnotesize", gap=3.5)
    a.view(-1.3, 1.3, -0.85, 1.35)
    for j in range(3):
        p, q = pos(j / 3), pos((j + 1) / 3)
        edge(b, p, q, COL[j], DASH[j])
    for j in range(3):
        p = pos(j / 3)
        b.point(p, r=1.9)
        b.label(p, str(j), pos=math.degrees(math.atan2(p[1], p[0])), size="footnotesize", gap=3.5)
    b.view(-1.3, 1.3, -0.85, 1.35)
