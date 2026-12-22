"""A9, Chapter 11, fig:hwm-sym2. The six weights of the symmetric square of C^3 for sl_3, with their basis vectors.

The program checks that the weights eps_i + eps_j are different, that the points with i < j are the midpoints of the sides,
and that they are the weights -eps_k of the dual of C^3.
"""

import math

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
W = {(i, j): (EPS[i][0] + EPS[j][0], EPS[i][1] + EPS[j][1]) for i in range(3) for j in range(i, 3)}
assert len({(round(x, 9), round(y, 9)) for x, y in W.values()}) == 6
for (i, j), p in W.items():
    if i < j:
        k = 3 - i - j
        assert all(abs(p[t] - (W[(i, i)][t] + W[(j, j)][t]) / 2) < 1e-12 and abs(p[t] + EPS[k][t]) < 1e-12 for t in (0, 1))

ALT = ("A triangle with the corners 2 eps_1 at the upper right, 2 eps_2 at the upper left and 2 eps_3 at the bottom, with "
       "the vectors e_1^2, e_2^2, e_3^2. The midpoints of the sides are -eps_3 at the top with e_1 e_2, -eps_2 at the "
       "right with e_1 e_3, and -eps_1 at the left with e_2 e_3. A small triangle joins the midpoints. A ring marks "
       "2 eps_1.")


@figure("a9-hwm-sym2", size=(FULL, 3.0), alt=ALT)
def sym2(c):
    c.polygon([W[(i, i)] for i in range(3)], fill=tint("accent", 0.9), color="accent", width=0.8)
    c.polygon([W[(0, 1)], W[(1, 2)], W[(0, 2)]], fill=tint("ink", 0.88), color="muted", width=0.6)
    c.point((0, 0), r=1.4, color="muted")
    c.label((0, 0), "0", pos="right", size="footnotesize", color="muted")
    for (i, j), p in W.items():
        c.point(p, r=2.4, color="ink")
        if i == j:
            text = rf"2\varepsilon_{i + 1}:\ e_{i + 1}^2"
            pos = "below" if i == 2 else "right" if i == 0 else "left"
        else:
            text = rf"-\varepsilon_{3 - i - j + 1}:\ e_{i + 1}e_{j + 1}"
            pos = "above" if (i, j) == (0, 1) else "right" if (i, j) == (0, 2) else "left"
        c.label(p, text, pos=pos, size="footnotesize", gap=8)
    c.circle(W[(0, 0)], 0.13, color="accent", width=1.1)
