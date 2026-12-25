"""N2, Chapter 2, fig:top-boxes-bw.

The cube-halving proof of the Bolzano-Weierstrass theorem in the plane: the square Q0 = [0, 1]^2, a quarter Q1, a
quarter Q2 of Q1 and a quarter Q3 of Q2, with the terms of a sequence as small dots, and the point a to which the
squares shrink.

The method: the sequence is x_k = a + (0.85 ** k) * (cos 2.4k, sin 2.4k) with a = (0.565, 0.435), clipped to Q0. The
program chooses at each step a quarter that contains infinitely many terms (in the sample: the most terms among the
later ones) and checks that it contains a and that its side halves.
"""

import math

import numpy as np

from mhb.figlib import figure

A = np.array([0.565, 0.435])
PTS = [A + 0.5 * 0.85 ** k * np.array([math.cos(2.4 * k), math.sin(2.4 * k)]) for k in range(60)]
PTS = [p for p in PTS if 0 <= p[0] <= 1 and 0 <= p[1] <= 1]
assert len(PTS) > 40
SQUARES = [(0.0, 0.0, 1.0)]
for _ in range(3):
    x, y, s = SQUARES[-1]
    h = s / 2
    quarters = [(x + i * h, y + j * h, h) for i in (0, 1) for j in (0, 1)]
    def count(q):
        return sum(q[0] <= p[0] <= q[0] + q[2] and q[1] <= p[1] <= q[1] + q[2] for p in PTS[20:])
    best = max(quarters, key=count)
    assert best[0] <= A[0] <= best[0] + h and best[1] <= A[1] <= best[1] + h
    SQUARES.append(best)
assert [s for _, _, s in SQUARES] == [1.0, 0.5, 0.25, 0.125]
ALT = ("A unit square Q0 cut into four by dashed lines. One quarter Q1, the lower right, is outlined more strongly; "
       "inside it a smaller square Q2, and inside that a smaller square Q3. Many small dots, the terms of a sequence, "
       "spiral in towards a point a inside Q3.")
LAB = ["Q_0", "Q_1", "Q_2", "Q_3"]


@figure("n2-boxes-bw", size=(2.8, 2.6), alt=ALT)
def boxes(c):
    c.view(-0.08, 1.12, -0.08, 1.08)
    for k, (x, y, s) in enumerate(SQUARES):
        pts = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
        if k:
            c.region(pts, k=0.92 - 0.06 * k)
        c.path(pts, color="accent" if k else "ink", width=0.6 + 0.2 * k, closed=True)
        c.segment((x + s / 2, y), (x + s / 2, y + s), color="muted", width=0.4, dash="dashed")
        c.segment((x, y + s / 2), (x + s, y + s / 2), color="muted", width=0.4, dash="dashed")
    c.label((0, 1), LAB[0], pos="above right", size="small")
    c.label((SQUARES[1][0] + 0.5, SQUARES[1][1] + 0.5), LAB[1], pos="below left", size="small")
    x2, y2, s2 = SQUARES[2]
    c.label((x2 + 0.75 * s2, y2 + 0.25 * s2), LAB[2], pos="center", size="small")
    x3, y3, s3 = SQUARES[3]
    c.label((x3, y3 + s3), LAB[3], pos="above right", size="small")
    for p in PTS:
        c.point(p, r=0.7, color="muted")
    c.point(A, color="accent")
    c.label(A, r"\mathbf{a}", pos="left", color="accent", gap=13)
