"""G1, Chapter 11, fig:cplt-baire-lch. The nested open sets in the Baire theorem for locally compact spaces.

An open set W holds the open sets V_1, V_2, V_3, drawn as nested ellipses, each closure inside the one before.
The dense open set U_2 misses the curve C_2 and U_3 misses the curve C_3; the curve C_2 runs through V_1 and
avoids the closure of V_2, and C_3 runs through V_2 and avoids the closure of V_3. A point p lies in the
innermost set. The program checks the nesting of the ellipses and that each curve avoids the next ellipse.
"""

import math

from mhb.figlib import FULL, figure

# (centre, semi-axes) of W, V_1, V_2, V_3
ELL = [((0.0, 0.0), (3.0, 1.6)), ((0.3, -0.1), (2.2, 1.2)), ((0.7, -0.25), (1.3, 0.75)), ((0.95, -0.35), (0.6, 0.35))]
P = (1.15, -0.4)


def inside(q, e, margin=0.0):
    (cx, cy), (a, b) = e
    return ((q[0] - cx) / a) ** 2 + ((q[1] - cy) / b) ** 2 < 1 - margin


def ring(e, n=80):
    (cx, cy), (a, b) = e
    return [(cx + a * math.cos(2 * math.pi * k / n), cy + b * math.sin(2 * math.pi * k / n)) for k in range(n)]


for outer, inner in zip(ELL, ELL[1:]):
    assert all(inside(q, outer, 0.02) for q in ring(inner))
assert inside(P, ELL[3])
C2 = [(-1.6 + 0.05 * k, 0.6 * math.sin(0.9 * (-1.6 + 0.05 * k)) - 0.1) for k in range(18)]  # x from -1.6 to -0.75
C3 = [(1.1 + 0.25 * math.sin(3 * t / 10), 0.05 + 0.06 * t) for t in range(6)]
assert all(inside(q, ELL[1]) and not inside(q, ELL[2]) for q in C2)
assert all(inside(q, ELL[2]) and not inside(q, ELL[3]) for q in C3)
ALT = ("Four nested ovals. The outer oval is labelled W, and inside it lie ovals V_1, V_2 and V_3, each inside the "
       "one before, shaded more darkly towards the centre. A curve C_2 runs through V_1 to the left of V_2, and a "
       "short curve C_3 runs through V_2 above V_3. A point p lies inside V_3.")


@figure("g1-cplt-baire-lch", size=(FULL * 0.7, 2.0), aspect="equal", alt=ALT)
def baire_lch(c):
    shades = [0.95, 0.9, 0.82, 0.7]
    for e, k in zip(ELL, shades):
        c.region(ring(e), color="accent" if e is not ELL[0] else "muted", k=k, edge="ink", width=0.6)
    for lab, q in [("W", (-2.6, 1.0)), ("V_1", (-1.4, 0.85)), ("V_2", (-0.2, 0.3)), ("V_3", (0.6, -0.33))]:
        c.label(q, lab, pos="center", size="scriptsize")
    c.path(C2, color="ink", width=1.0, dash="dashed")
    c.label(C2[0], "C_2", pos="left", size="scriptsize")
    c.path(C3, color="ink", width=1.0, dash="dashed")
    c.label(C3[-1], "C_3", pos="above right", size="scriptsize")
    c.point(P, r=1.6, color="accent")
    c.label(P, "p", pos="right", size="scriptsize", color="accent")
    c.view(-3.2, 3.2, -1.75, 1.75)
