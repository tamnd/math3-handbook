"""N9, Chapter 1, fig:pcl-conics. The level sets Q(p, q) = 1 of three symbols.

(a) p^2 + q^2 (elliptic), (b) p^2 (parabolic), (c) p^2 - q^2 (hyperbolic), with the lines Q = 0 dashed in (c). The
program checks the sign of b^2 - ac for each form and that all drawn points satisfy the equation of their curve.
"""

import math

from mhb.figlib import FULL, figure

FORMS = [(1, 0, 1), (1, 0, 0), (1, 0, -1)]
assert [b * b - a * c for a, b, c in FORMS] == [-1, 0, 1]


def q(form, p):
    a, b, c = form
    return a * p[0] ** 2 + 2 * b * p[0] * p[1] + c * p[1] ** 2


M = 1.9
CIRCLE = [(math.cos(t * math.pi / 100), math.sin(t * math.pi / 100)) for t in range(201)]
LINES = [[(s, -M), (s, M)] for s in (-1, 1)]
TOP = math.asinh(M)
BRANCHES = [[(s * math.cosh(-TOP + 2 * TOP * i / 100), math.sinh(-TOP + 2 * TOP * i / 100)) for i in range(101)]
            for s in (-1, 1)]
for form, curves in zip(FORMS, ([CIRCLE], LINES, BRANCHES)):
    assert all(abs(q(form, p) - 1) < 1e-9 for curve in curves for p in curve)
assert q(FORMS[2], (M, M)) == 0 and q(FORMS[2], (M, -M)) == 0

ALT = ("Three panels with axes p and q. Left: a circle of radius 1. Middle: the two vertical lines p = 1 and p = -1. "
       "Right: a hyperbola with two branches that open to the left and to the right, and its two dashed diagonal "
       "asymptotes.")


@figure("n9-pcl-conics", size=(FULL * 0.95, 1.85), panels=3, share=False, aspect="equal", alt=ALT)
def conics(one, two, three):
    for c, curves, cap in ((one, [CIRCLE], "(a) $p^2 + q^2 = 1$"), (two, LINES, "(b) $p^2 = 1$"),
                           (three, BRANCHES, "(c) $p^2 - q^2 = 1$")):
        c.axes(-2.2, 2.2, -2.0, 2.0, xlabel="", ylabel="", xticks=(), yticks=(), over=0.3, zero="")
        c.label((2.5, 0), "p", pos="below", size="footnotesize", gap=3)
        c.label((0, 2.3), "q", pos="right", size="footnotesize", gap=3)
        if c is three:
            c.segment((-M, -M), (M, M), color="muted", dash="dashed")
            c.segment((-M, M), (M, -M), color="muted", dash="dashed")
        for curve in curves:
            c.curve(curve)
        c.caption = cap
