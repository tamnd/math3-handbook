"""G13, Chapter 2, fig:aff-zx. Spec Z[x] with the fibres over 2, 3, 5 and 7 and the curve x^2 + 1 = 0.

Over p the points (p, x - r) stand at equal distances, r = 0, ..., p - 1. The program finds the points of the curve
x^2 + 1 = 0 and of the curve 2x - 1 = 0 in each fibre by trying all r.
"""

import math

from mhb.figlib import FULL, figure, tint

PRIMES = [2, 3, 5, 7]
ROOTS = {p: [r for r in range(p) if (r * r + 1) % p == 0] for p in PRIMES}
HALF = {p: [r for r in range(p) if (2 * r - 1) % p == 0] for p in PRIMES}
assert ROOTS == {2: [1], 3: [], 5: [2, 3], 7: []} and (2 * 1) % 2 == 0       # over 2 the zero 1 is double
assert HALF == {2: [], 3: [2], 5: [3], 7: [4]}
assert set(ROOTS[5]) & set(HALF[5]) == {3}                                    # the curves meet over 5
X = {2: 1.6, 3: 3.4, 5: 5.2, 7: 7.0}
H = 3.4                                                                       # the height of a fibre
MID = H / 2


def height(p, r):
    return H * r / p


# The two branches of x^2 + 1 = 0: through the zeros over 5, and one common point over 3 and 7, of degree 2. Over 2 the
# zero is r = 1, at half the height, and the branches start there with a vertical tangent.
UP, DOWN = height(5, 3), height(5, 2)
assert height(2, 1) == MID and abs(UP + DOWN - 2 * MID) < 1e-9


def branch(x, s):
    gap = math.sqrt(max(0, x - X[2])) * abs((x - X[3]) * (x - X[7]))
    unit = math.sqrt(X[5] - X[2]) * abs((X[5] - X[3]) * (X[5] - X[7]))
    return MID + s * (UP - MID) * gap / unit


assert abs(branch(X[5], 1) - UP) < 1e-9 and abs(branch(X[5], -1) - DOWN) < 1e-9
assert all(abs(branch(X[p], 1) - branch(X[p], -1)) < 1e-9 for p in (2, 3, 7))

ALT = ("A horizontal line, Spec Z, with the points 2, 3, 5 and 7 and at the left the point (0). Over each prime p a vertical "
       "line with p small dots, the points (p, x - r). A curve with two branches is x^2 + 1 = 0. It has one point with a "
       "ring around it over 2, one large hollow point over 3 and over 7, and two points over 5, r = 2 and r = 3. Small "
       "squares mark the zeros of 2x - 1: r = 2 over 3, r = 3 over 5 and r = 4 over 7, and none over 2. Over (0) stands "
       "a dashed line with a point for (x^2 + 1).")


@figure("g13-aff-zx", size=(FULL, 2.9), alt=ALT)
def zx(c):
    base = -0.6
    c.segment((-0.4, base), (7.9, base), color=tint("accent", 0.45), width=2.0)
    c.label((7.9, base), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    c.segment((0, 0), (0, H), color=tint("accent", 0.45), width=1.0, dash="dashed")
    c.label((0, base), "(0)", pos="below", size="footnotesize")
    c.point((0, MID), color="accent")
    c.label((0, MID), "(x^2 + 1)", pos="left", size="footnotesize")
    c.label((0, H), r"\mathbb{A}^1_{\mathbb{Q}}", pos="above", size="footnotesize")
    xs = [X[2] + (7.8 - X[2]) * (k / 240) ** 2 for k in range(241)]
    for s in (1, -1):
        c.curve([(x, branch(x, s)) for x in xs])
    c.label((7.8, branch(7.8, 1)), "x^2 + 1 = 0", pos="right", size="footnotesize", color="accent")
    for p, x in X.items():
        c.segment((x, 0), (x, H), color=tint("accent", 0.45), width=1.0)
        c.point((x, base), color="accent")
        c.label((x, base), str(p), pos="below", size="footnotesize")
        c.label((x, H), rf"\mathbb{{A}}^1_{{\mathbb{{F}}_{p}}}", pos="above", size="footnotesize")
        for r in range(p):
            c.point((x, height(p, r)), color="muted", r=1.0)
        for r in ROOTS[p]:
            c.point((x, height(p, r)), color="accent", r=2.2)
            at = (x - 0.17, MID) if p == 2 else (x + 0.08, height(p, r) + math.copysign(0.3, height(p, r) - MID))
            c.label(at, f"r = {r}", pos="left" if p == 2 else "right", size="scriptsize", gap=3)
        if not ROOTS[p]:
            c.point((x, MID), color="accent", hollow=True, r=3.4)
        for r in HALF[p]:
            y, d = height(p, r), 0.115
            c.polygon([(x - d, y - d), (x + d, y - d), (x + d, y + d), (x - d, y + d)], color="ink", width=0.8)
    c.circle((X[2], MID), 0.17, color="accent", width=0.8)
