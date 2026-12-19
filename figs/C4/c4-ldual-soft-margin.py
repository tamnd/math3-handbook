"""C4, Chapter 4, fig:ldual-soft-margin. The soft margin for three values of C.

The points are those of fig:ldual-svm with two more points in each class on the wrong side: (3.3, 2.9) and
(3.9, 2.4) with the label -1, and (2.2, 1.9) and (1.6, 2.9) with the label +1. The program solves the dual with the
box 0 <= lam <= C by svm in _c4dual.py for C = 0.05, 0.2 and 10, and checks the widths 2/|w| and the numbers of support
vectors in the caption, that the four added points are on the wrong side of the hyperplane, and the KKT conditions:
lam_k = 0 needs the margin >= 1, 0 < lam_k < C needs the margin = 1, and lam_k = C needs the margin <= 1."""

import math

from mhb.figlib import FULL, figure

from _c4dual import svm

NEG = [(0.5, 1.0), (1.0, 2.2), (1.5, 0.6), (0.8, 3.0), (2.0, 1.5), (1.2, 1.4), (0.3, 2.4), (2.4, 0.5), (1.9, 2.6),
       (3.3, 2.9), (3.9, 2.4)]
POS = [(3.5, 2.8), (4.2, 1.8), (3.8, 3.8), (4.8, 3.0), (3.2, 4.4), (5.0, 2.0), (4.4, 4.6), (3.0, 3.6), (4.0, 1.2),
       (2.2, 1.9), (1.6, 2.9)]
A, Y = NEG + POS, [-1] * len(NEG) + [1] * len(POS)
ADDED = {(3.3, 2.9), (3.9, 2.4), (2.2, 1.9), (1.6, 2.9)}
CASES = ((0.05, 3.70, 18), (0.2, 2.62, 12), (10.0, 2.15, 10))
SOL = []
for C, width, count in CASES:
    lam, w, beta = svm(A, Y, C)
    sv = [k for k in range(len(A)) if lam[k] > 1e-9]
    assert round(2 / math.hypot(*w), 2) == width and len(sv) == count
    for k, (a, y) in enumerate(zip(A, Y)):
        m = y * (w[0] * a[0] + w[1] * a[1] + beta)
        if lam[k] <= 1e-9:
            assert m >= 1 - 1e-6
        elif lam[k] < C - 1e-9:
            assert abs(m - 1) < 1e-6
        else:
            assert m <= 1 + 1e-6
        assert (m < 0) == (a in ADDED)
    SOL.append((C, w, beta, sv))

ALT = ("Three panels with the same 22 points, eleven hollow and eleven filled. Two hollow points lie among the filled "
       "ones and two filled points among the hollow ones. Each panel shows a separating line with a dashed line on "
       "each side, and the support vectors circled. For C = 0.05 the strip is wide and holds many points; for "
       "C = 0.2 it is narrower; for C = 10 it is the narrowest, with fewer circled points.")


def inbox(w, beta, level, box=(0.0, 5.3, 0.0, 4.8)):
    """The two ends of the segment of the line w . a + beta = level inside the box."""
    x0, x1, y0, y1 = box
    ends = []
    for x in (x0, x1):
        y = (level - beta - w[0] * x) / w[1]
        if y0 <= y <= y1:
            ends.append((x, y))
    for y in (y0, y1):
        x = (level - beta - w[1] * y) / w[0]
        if x0 <= x <= x1:
            ends.append((x, y))
    ends.sort()
    assert len(ends) >= 2
    return ends[0], ends[-1]


@figure("c4-ldual-soft-margin", size=(FULL, 2.3), panels=3, share=False, alt=ALT)
def soft_margin(*cs):
    for c, (C, w, beta, sv) in zip(cs, SOL):
        c.view(-0.3, 5.5, -0.3, 5.0)
        c.polygon([(0, 0), (5.3, 0), (5.3, 4.8), (0, 4.8)], color="light", width=0.4)
        for level, dash in ((0, "solid"), (-1, "dashed"), (1, "dashed")):
            p, q = inbox(w, beta, level)
            c.segment(p, q, color="ink" if level == 0 else "muted", width=0.7, dash=dash)
        for k, (a, y) in enumerate(zip(A, Y)):
            c.point(a, hollow=y < 0, color="ink", r=1.4)
            if k in sv:
                c.circle(a, 0.17, color="accent", width=0.6)
        c.caption = f"$C = {C:g}$"
