"""A9, Chapter 11, fig:hwm-adjoint-sl3. The weights of the adjoint module of sl_3 with their multiplicities.

The program counts the matrix units E_ij with i != j and the diagonal matrices of trace 0 at each weight, and checks that
the multiplicities have the sum 8 with 2 at the center.
"""

import math
from collections import Counter

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]


def point(w):
    return tuple(sum(k * e[i] for k, e in zip(w, EPS)) for i in (0, 1))


def coords(w):
    """The coefficients of a weight of sum 0 on alpha_1 = eps_1 - eps_2 and alpha_2 = eps_2 - eps_3."""
    assert sum(w) == 0
    return w[0], -w[2]


MULT = Counter()
for i in range(3):
    for j in range(3):
        if i != j:
            MULT[coords(tuple((k == i) - (k == j) for k in range(3)))] += 1
MULT[(0, 0)] += 2      # E_11 - E_22 and E_22 - E_33
assert sum(MULT.values()) == 8 and MULT[(0, 0)] == 2 and len(MULT) == 7
A1, A2 = point((1, -1, 0)), point((0, 1, -1))
NAMES = {(1, 0): r"\alpha_1", (0, 1): r"\alpha_2", (1, 1): r"\alpha_1 + \alpha_2", (-1, 0): r"-\alpha_1",
         (0, -1): r"-\alpha_2", (-1, -1): r"-\alpha_1 - \alpha_2", (0, 0): "0"}
ALT = ("A regular hexagon. Each corner is a root with the multiplicity 1 in a circle: alpha_1, alpha_1 + alpha_2, "
       "alpha_2, -alpha_1, -alpha_1 - alpha_2 and -alpha_2, counterclockwise from the right. The center is the weight 0 "
       "with multiplicity 2. Arrows labeled -alpha_1 and -alpha_2 lead from each weight to the lower ones.")


def at(w):
    return w[0] * A1[0] + w[1] * A2[0], w[0] * A1[1] + w[1] * A2[1]


@figure("a9-hwm-adjoint-sl3", size=(FULL, 3.0), alt=ALT)
def adjoint(c):
    ring = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
    c.polygon([at(w) for w in ring], fill=tint("accent", 0.9), color="muted", width=0.5)
    r = 0.17
    for w in MULT:
        for step, color in (((1, 0), "accent"), ((0, 1), "ink")):
            v = (w[0] - step[0], w[1] - step[1])
            if v in MULT:
                p, q = at(w), at(v)
                d = math.hypot(q[0] - p[0], q[1] - p[1])
                u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
                c.arrow((p[0] + u[0] * (r + 0.03), p[1] + u[1] * (r + 0.03)),
                        (q[0] - u[0] * (r + 0.03), q[1] - u[1] * (r + 0.03)), color=color, width=0.9)
    for w, m in MULT.items():
        c.circle(at(w), r, fill="white", color="ink", width=0.7)
        c.label(at(w), str(m), pos="center", size="footnotesize")
        if w != (0, 0):
            c.label(at(w), NAMES[w], pos="right" if at(w)[0] > 0 else "left", size="footnotesize", gap=13)
    c.label(at((0, 0)), "0", pos="below", size="footnotesize", gap=13)
    top = at((1, 1))
    c.arrow((3.1, 0.45), (2.5, 0.45), color="accent", width=0.9)
    c.label((3.1, 0.45), r"-\alpha_1", pos="right", size="footnotesize", color="accent")
    c.arrow((2.65, -0.25), (2.95, -0.25 - 0.3 * math.sqrt(3)), color="ink", width=0.9)
    c.label((2.95, -0.45), r"-\alpha_2", pos="right", size="footnotesize")
    assert top[1] > 0
