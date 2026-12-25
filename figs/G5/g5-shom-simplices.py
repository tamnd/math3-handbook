"""G5, Chapter 6, fig:shom-simplices. The standard simplices of dimension 0 to 3.

Each simplex is drawn with its vertices e_0, ..., e_n. The tetrahedron is a parallel projection of the points
(0, 0, 0), (1, 0, 0), (0.35, 0.8, 0) and (0.45, 0.3, 0.9). Each edge carries an arrow from the lower vertex to the higher
one, and the face of Delta^3 opposite to e_0 is shaded. The program checks the counts of edges, that each arrow goes
up in the order, and that the shaded face is the image of the face map delta_0, the vertices other than e_0.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure


def proj(p):
    x, y, z = p
    return np.array([x + 0.25 * y, 0.35 * y + z])


TET = [proj(p) for p in ((0, 0, 0), (1, 0, 0), (0.35, 0.8, 0), (0.45, 0.3, 0.9))]
TRI = [np.array(p, float) for p in ((0, 0), (1, 0), (0.45, 0.8))]
SEG = [np.array(p, float) for p in ((0, 0.3), (1, 0.3))]


def edges(n):
    return list(itertools.combinations(range(n + 1), 2))


for n in range(4):
    assert len(edges(n)) == (n + 1) * n // 2
    assert all(i < j for i, j in edges(n))
FACE0 = [i for i in range(4) if i != 0]                    # delta_0 sends e_0, e_1, e_2 to e_1, e_2, e_3
assert FACE0 == [1, 2, 3]

ALT = ("Four pictures. A single point e zero. A segment from e zero to e one with an arrow. A triangle with "
       "vertices e zero, e one, e two and arrows on its edges from lower to higher index. A tetrahedron with "
       "vertices e zero to e three, arrows on its six edges, and the face e one e two e three shaded.")

POS = {0: "below left", 1: "below right", 2: "above", 3: "above"}


def draw(c, V, n, shade=None, hidden=(), pos=POS):
    if shade:
        c.region([V[i] for i in shade], color="accent", k=0.65)
    for i, j in edges(n):
        dash = "dashed" if (i, j) in hidden else "solid"
        c.segment(V[i], V[j], color="ink", width=0.8, dash=dash)
        c.arrow(V[i] + 0.45 * (V[j] - V[i]), V[i] + 0.58 * (V[j] - V[i]), width=0.8)
    for i in range(n + 1):
        c.point(V[i], f"e_{i}", pos=pos[i], r=1.8, size="footnotesize", halo=True)


@figure("g5-shom-simplices", size=(FULL * 0.95, 1.35), panels=4, ratios=(0.35, 1.1, 1.1, 1.3), alt=ALT)
def plot(a, b, c, d):
    a.point((0, 0.3), "e_0", pos="below", r=1.8, size="footnotesize")
    a.view(-0.3, 0.3, -0.1, 1.0)
    draw(b, SEG, 1)
    b.view(-0.1, 1.1, -0.1, 1.0)
    draw(c, TRI, 2)
    draw(d, TET, 3, shade=FACE0, hidden=((0, 2),), pos={**POS, 2: "above left"})
