"""G1, Chapter 3, fig:spq-subspace. Open sets of a subspace are traces of open sets.

(a) The line A = R x {0} in the plane and the open disc D of centre (0.4, 0.5) and radius 0.9. The trace D cap A is the
open interval (0.4 - h, 0.4 + h) x {0} with h = sqrt(0.9^2 - 0.5^2); the program computes h and checks the ends.
(b) The subspace Y = [0, 1] of R. The set [0, 1/2) is the trace of (-1/2, 1/2), so it is open in Y, though it is not
open in R.
"""

import math

from mhb.figlib import FULL, MARK, figure

C, RAD = (0.4, 0.5), 0.9
H = math.sqrt(RAD ** 2 - C[1] ** 2)
for x in (C[0] - H, C[0] + H):
    assert abs(math.dist((x, 0), C) - RAD) < 1e-12
assert math.dist((C[0], 0), C) < RAD
ALT = ("Two panels. (a) A horizontal line A and a dashed circle bounding an open disc D that crosses it; the part of A "
       "inside the disc is a thick open interval with hollow ends. (b) A segment Y from 0 to 1 on a number line. The "
       "dashed open interval from -1/2 to 1/2 is drawn above it, and the part [0, 1/2) of Y is thick, with a filled "
       "dot at 0 and a hollow dot at 1/2.")


@figure("g1-spq-subspace", size=(FULL, 1.9), panels=2, alt=ALT)
def subspace(a, b):
    a.view(-1.0, 1.9, -0.55, 1.55)
    a.circle(C, RAD, color="ink", width=0.8, dash="dashed", fill="accent!15")
    a.segment((-0.9, 0), (1.8, 0), color="ink", width=0.9, layer=MARK)
    a.segment((C[0] - H, 0), (C[0] + H, 0), color="accent", width=2.6)
    a.point((C[0] - H, 0), r=1.7, hollow=True, color="accent")
    a.point((C[0] + H, 0), r=1.7, hollow=True, color="accent")
    a.label((1.8, 0), "A", pos="below", size="footnotesize", gap=3)
    a.label((C[0] + 0.45, 1.0), "D", pos="center", size="footnotesize")
    a.label((C[0], 0), r"D \cap A", pos="below", size="footnotesize", color="accent", gap=4)
    b.view(-0.85, 1.35, -0.55, 0.75)
    b.segment((-0.8, 0), (1.3, 0), color="muted", width=0.6)
    b.segment((0, 0), (1, 0), color="ink", width=1.2)
    b.segment((-0.5, 0.32), (0.5, 0.32), color="ink", width=0.8, dash="dashed")
    b.point((-0.5, 0.32), r=1.5, hollow=True)
    b.point((0.5, 0.32), r=1.5, hollow=True)
    b.label((0, 0.32), r"(-\tfrac12, \tfrac12)", pos="above", size="footnotesize", gap=3)
    b.segment((0, 0), (0.5, 0), color="accent", width=2.6)
    b.point((0, 0), r=1.7, color="accent")
    b.point((0.5, 0), r=1.7, hollow=True, color="accent")
    for x, t in ((0, "0"), (0.5, r"\tfrac12"), (1, "1")):
        b.label((x, 0), t, pos="below", size="footnotesize", gap=4)
    b.point((1, 0), r=1.5)
    b.label((1.0, 0), "Y", pos="above", size="footnotesize", gap=4)
