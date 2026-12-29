"""G24, Chapter 7, fig:lgt-ptolemy: Ptolemy's theorem, and the triangle of feet that proves it.

(a) Four points of the unit circle in the order A, B, C, D. The program asserts |AC| |BD| = |AB| |CD| + |AD| |BC|.
(b) A point D inside the triangle ABC, and so off its circumcircle. The program computes the feet D_a, D_b, D_c on BC,
CA, AB, and asserts |D_c D_a| = b |DB| / (2R), |D_b D_c| = a |DA| / (2R), |D_a D_b| = c |DC| / (2R), and the strict
triangle inequality |D_c D_a| < |D_c D_b| + |D_b D_a|.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circumcircle, dist, foot, on_circle, pt, right_mark, sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

G = (pt(0.0, 0.0), 1.0)
QA, QB, QC, QD = (on_circle(G, t) for t in (110.0, 175.0, 300.0, 20.0))
assert np.isclose(dist(QA, QC) * dist(QB, QD), dist(QA, QB) * dist(QC, QD) + dist(QA, QD) * dist(QB, QC))

A, B, C = pt(0.7, 1.8), pt(0.0, 0.0), pt(2.4, 0.0)
D = pt(1.45, 0.55)
O, R = circumcircle(A, B, C)
a, b, c = sides(A, B, C)
Da, Db, Dc = foot(D, B, C), foot(D, C, A), foot(D, A, B)
assert np.isclose(dist(Dc, Da), b * dist(D, B) / (2 * R))
assert np.isclose(dist(Db, Dc), a * dist(D, A) / (2 * R))
assert np.isclose(dist(Da, Db), c * dist(D, C) / (2 * R))
assert dist(Dc, Da) < dist(Dc, Db) + dist(Db, Da) - 1e-3
assert dist(O, D) < R - 1e-3

ALT = ("Two panels. (a) A circle with four points A, B, C, D on it in this order, the quadrilateral ABCD, and its two "
       "diagonals AC and BD in colour. (b) A triangle ABC in a dashed circumcircle, and a point D inside it. Segments "
       "from D meet BC, CA, AB at right angles in D_a, D_b, D_c, and these three feet form a coloured triangle.")


@figure("g24-lgt-ptolemy", size=(4.6, 2.2), panels=2, alt=ALT)
def ptolemy(p, q):
    p.circle(*G, color="muted", width=0.6)
    p.polygon([QA, QB, QC, QD], color="ink", width=1.0)
    p.segment(QA, QC, color="accent", width=0.9)
    p.segment(QB, QD, color="accent", width=0.9)
    for X, name in ((QA, "A"), (QB, "B"), (QC, "C"), (QD, "D")):
        p.point(X, name, pos=float(np.degrees(np.arctan2(X[1], X[0]))))
    p.caption = "$D$ on the circle"
    q.circle(O, R, color="muted", width=0.6, dash="dashed")
    q.polygon([A, B, C], color="ink", width=1.0)
    q.polygon([Da, Db, Dc], color="accent", width=0.9)
    for X in (Da, Db, Dc):
        q.segment(D, X, color="ink", width=0.6)
    right_mark(q, Da, C, D)
    right_mark(q, Db, A, D)
    right_mark(q, Dc, B, D)
    q.point(A, "A", pos=90)
    q.point(B, "B", pos=210)
    q.point(C, "C", pos=-30)
    q.point(D, "D", pos=210)
    q.point(Da, "D_a", pos=-90)
    q.point(Db, "D_b", pos=20)
    q.point(Dc, "D_c", pos=160)
    q.caption = "$D$ off the circle"
