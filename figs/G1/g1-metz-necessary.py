"""G1, Chapter 10, fig:metz-necessary. The necessary conditions of prop:metz-necessary as regions.

A rounded box holds the Hausdorff spaces. Inside it, two overlapping ellipses hold the normal spaces (left) and the
first countable spaces (right), and a small ellipse in their overlap holds the metrizable spaces, with R as an
example. The Sorgenfrey line R_l sits in the overlap outside the small ellipse; [0, omega_1] and [0, 1]^R sit in the
normal ellipse only; the Moore plane sits in the first countable ellipse only (ex:metz-not-metrizable). The program
checks each example against the ellipses.
"""

import math

from mhb.figlib import FULL, figure

BOX = (0.0, 0.0, 8.0, 3.2)
NORMAL = ((3.0, 1.5), 2.6, 1.25)
FIRST = ((5.0, 1.5), 2.6, 1.25)
METRIC = ((4.0, 1.25), 0.55, 0.45)


def inside(p, e):
    (cx, cy), rx, ry = e
    return ((p[0] - cx) / rx) ** 2 + ((p[1] - cy) / ry) ** 2 < 1


EXAMPLES = [  # (point, text, is math, in normal, in first countable, in metrizable)
    ((4.0, 1.22), r"\mathbb{R}", True, True, True, True),
    ((4.0, 2.25), r"\mathbb{R}_{\ell}", True, True, True, False),
    ((1.35, 1.85), r"[0, \omega_1]", True, True, False, False),
    ((1.35, 1.15), r"[0, 1]^{\mathbb{R}}", True, True, False, False),
    ((6.75, 1.5), "Moore plane", False, False, True, False),
]
for p, _, _, n, f, m in EXAMPLES:
    assert inside(p, NORMAL) == n and inside(p, FIRST) == f and inside(p, METRIC) == m
ALT = ("A rounded box labelled Hausdorff holds two overlapping ellipses, labelled normal on the left and first "
       "countable on the right. In their overlap is a small ellipse labelled metrizable, with R inside it. The "
       "Sorgenfrey line is in the overlap but outside the small ellipse. The spaces zero to omega one closed and "
       "the cube indexed by R are in the normal ellipse only. The Moore plane is in the first countable ellipse "
       "only.")


def ellipse(c, e, color, k=None):
    (cx, cy), rx, ry = e
    pts = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in [2 * math.pi * i / 120 for i in range(120)]]
    if k is None:
        c.path(pts, color=color, width=0.9, closed=True)
    else:
        c.region(pts, color=color, k=k, edge=color, width=0.7)


@figure("g1-metz-necessary", size=(FULL * 0.85, 2.3), alt=ALT)
def necessary(c):
    c.rounded_rect(*BOX, r=0.2, color="ink", width=0.7)
    c.text((0.15, 3.0), "Hausdorff", pos="right", size="footnotesize")
    ellipse(c, NORMAL, "accent")
    ellipse(c, FIRST, "ink")
    ellipse(c, METRIC, "accent", 0.7)
    c.text((0.85, 2.65), "normal", pos="center", size="footnotesize")
    c.text((7.0, 2.92), "first countable", pos="center", size="footnotesize")
    c.text((4.0, 0.62), "metrizable", pos="center", size="scriptsize")
    for p, s, is_math, *_ in EXAMPLES:
        if is_math:
            c.label(p, s, pos="center", size="footnotesize")
        else:
            c.text(p, s, pos="center", size="footnotesize")
