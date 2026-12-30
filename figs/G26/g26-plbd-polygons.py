"""G26, Chapter 10, fig:plbd-polygons. Regular polygons and their polars.

(a) The regular pentagon P_5 with its vertices on the unit circle and its polar. The polar of a polygon with the
vertices v_k is the set of y with <v_k, y> <= 1 for all k; for P_5 it is the pentagon whose edges touch the circle at
the vertices of P_5. (b) The products vol(P_m) vol(P_m polar) = m^2 sin^2(pi/m) for m = 3, ..., 8, below pi^2.
The program computes the polar as an intersection of half-planes, checks the closed form, and checks the bound.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def regular(m, r=1.0, phase=math.pi / 2):
    a = phase + 2 * math.pi * np.arange(m) / m
    return r * np.column_stack([np.cos(a), np.sin(a)])


def area(p):
    x, y = p[:, 0], p[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def polar(p):
    """The vertices of the polar of a polygon with 0 inside: the solutions of <v_k, y> = 1 = <v_{k+1}, y>."""
    q = []
    for k in range(len(p)):
        a, b = p[k], p[(k + 1) % len(p)]
        q.append(np.linalg.solve(np.array([a, b]), np.ones(2)))
    return np.array(q)


P5 = regular(5)
Q5 = polar(P5)
# the edges of the polar touch the unit circle at the vertices of P5: the edge <v_k, y> = 1 has v_k as its foot
for k in range(5):
    a, b = Q5[k - 1], Q5[k]
    assert np.allclose(P5[k] @ a, 1) and np.allclose(P5[k] @ b, 1)
    assert np.allclose((a + b) / 2, P5[k])
assert np.allclose(np.linalg.norm(Q5, axis=1), 1 / math.cos(math.pi / 5))

MS = list(range(3, 9))
PROD = []
for m in MS:
    p = regular(m)
    v = area(p) * area(polar(p))
    assert np.allclose(v, m * m * math.sin(math.pi / m) ** 2)
    assert v < math.pi ** 2
    PROD.append(v)
assert np.allclose(PROD[0], 6.75)
assert all(x < y for x, y in zip(PROD, PROD[1:]))
print("products", [round(x, 4) for x in PROD])

S = 0.3          # vertical scale of panel (b): the height y is drawn at S * y
ALT = ("Left: a regular pentagon inside the unit circle with its five corners on the circle, and a larger pentagon, "
       "turned by a fifth of a half turn, whose sides touch the circle at these corners. Right: six dots for the "
       "products of the areas for the regular polygons with 3 to 8 sides; they rise from 6.75 towards a horizontal "
       "dashed line at pi squared and stay below it.")


@figure("g26-plbd-polygons", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def polygons(a, b):
    t = np.linspace(0, 2 * math.pi, 241)
    a.path(np.column_stack([np.cos(t), np.sin(t)]), color="muted", width=0.5)
    a.region(Q5, color="accent")
    a.polygon(Q5, color="accent", width=1.0)
    a.polygon(P5, color="ink", width=0.8)
    a.label((0.0, 0.0), "P_5", pos="center")
    a.label(Q5[3], r"P_5^\circ", pos="right", gap=4)

    b.axes(2.4, 8.6, 0, S * 10.2, xlabel="m", ylabel="", xticks=MS, yticks=[S * k for k in (0, 2, 4, 6, 8, 10)],
           yticklabels=["0", "2", "4", "6", "8", "10"], origin=(2.4, 0), zero="")
    b.segment((2.4, S * math.pi ** 2), (8.6, S * math.pi ** 2), color="muted", dash="dashed", width=0.6)
    b.label((8.6, S * math.pi ** 2), r"\pi^2", pos="right", gap=3, size="footnotesize")
    for m, v in zip(MS, PROD):
        b.point((m, S * v), r=1.6, color="accent")
