"""A9, Chapter 11, fig:hwm-g2-seven. The seven weights of the module L(1, 0) of G_2.

The program finds the short roots and the long roots by reflections, checks that the weights are the short roots and 0,
and that each step of the path from omega_1 to -omega_1 subtracts a simple root and stays in the set of the weights.
"""

import math

from mhb.figlib import FULL, figure, tint

A = ((2, -1), (-3, 2))               # <alpha_i, alpha_j>, with alpha_1 short
S = 1.35
V1, V2 = (S, 0.0), (-1.5 * S, S * math.sqrt(3) / 2)


def norm(r):
    return r[0] ** 2 - 3 * r[0] * r[1] + 3 * r[1] ** 2       # (alpha_1, alpha_1) = 1


def at(r):
    return r[0] * V1[0] + r[1] * V2[0], r[0] * V1[1] + r[1] * V2[1]


ROOTS = {(1, 0), (0, 1)}
while True:
    more = set(ROOTS)
    for x, y in ROOTS:
        p = [x * A[0][j] + y * A[1][j] for j in (0, 1)]
        more |= {(x - p[0], y), (x, y - p[1])}
    if more == ROOTS:
        break
    ROOTS = more
SHORT = {r for r in ROOTS if norm(r) == 1}
LONG = {r for r in ROOTS if norm(r) == 3}
assert len(SHORT) == len(LONG) == 6
WEIGHTS = SHORT | {(0, 0)}
STEPS = (1, 2, 1, 1, 2, 1)
PATH = [(2, 1)]
for k in STEPS:
    x, y = PATH[-1]
    PATH.append((x - 1, y) if k == 1 else (x, y - 1))
assert set(PATH) == WEIGHTS and len(PATH) == 7 and PATH[-1] == (-2, -1)
NAMES = {(2, 1): (r"\omega_1 = 2\alpha_1 + \alpha_2", "right"), (1, 1): (r"\alpha_1 + \alpha_2", "left"),
         (1, 0): (r"\alpha_1", "right"), (-1, 0): (r"-\alpha_1", "left"),
         (-1, -1): (r"-\alpha_1 - \alpha_2", "right"), (-2, -1): (r"-\omega_1", "left")}
ALT = ("A regular hexagon whose corners are the six short roots of G_2, with 0 at the center. Each of the seven weights "
       "has multiplicity 1. Six thin arrows show the long roots, which end outside the hexagon. A path of six arrows leads "
       "from omega_1, up and to the right, over alpha_1 + alpha_2, alpha_1, 0, -alpha_1 and -alpha_1 - alpha_2 to -omega_1. "
       "The horizontal arrows are f_1 and the slanted ones are f_2.")


@figure("a9-hwm-g2-seven", size=(FULL, 3.6), alt=ALT)
def seven(c):
    ring = sorted(SHORT, key=lambda r: math.atan2(at(r)[1], at(r)[0]))
    c.polygon([at(r) for r in ring], fill=tint("accent", 0.9), color="muted", width=0.5)
    for r in LONG:
        c.arrow((0, 0), at(r), color="muted", width=0.6)
    c.label(at((0, 1)), r"\alpha_2", pos="left", size="footnotesize", gap=5, color="muted")
    c.label(at((3, 2)), r"\omega_2 = 3\alpha_1 + 2\alpha_2", pos="right", size="footnotesize", gap=6, color="muted")
    r0 = 0.17
    for p, q, k in zip(PATH, PATH[1:], STEPS):
        a, b = at(p), at(q)
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        color = "accent" if k == 1 else "ink"
        c.arrow((a[0] + u[0] * (r0 + 0.03), a[1] + u[1] * (r0 + 0.03)), (b[0] - u[0] * (r0 + 0.03), b[1] - u[1] * (r0 + 0.03)),
                color=color, width=1.3)
        t = 0.45 if k == 2 else 0.5 if a[1] == b[1] == 0 else 0.3
        m = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        if k == 1:
            c.label(m, "f_1", pos="below" if m[1] < 0.5 else "above", size="footnotesize", gap=5, color=color)
        else:
            side = 0.17 if m[1] > 0 else -0.17
            c.label((m[0] - side * u[1], m[1] + side * u[0]), "f_2", pos="center", size="footnotesize", color=color)
    for w, (name, pos) in NAMES.items():
        c.circle(at(w), r0, fill="white", color="ink", width=0.7)
        c.label(at(w), "1", pos="center", size="footnotesize")
        c.label(at(w), name, pos=pos, size="footnotesize", gap=13)
    c.circle((0, 0), r0, fill="white", color="ink", width=0.7)
    c.label((0, 0), "1", pos="center", size="footnotesize")
    c.label((0.15, 0.27), "0", pos="center", size="footnotesize")
