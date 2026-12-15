"""T1, Chapter 4, fig:rcp-gauss-sum. The Gauss sum for p = 13 as a walk of twelve unit steps.

With zeta = e^(2 pi i/13), the walk starts at 0 and adds (a/13) zeta^a for a = 1, ..., 12 in turn: blue arrows for the
six squares 1, 3, 4, 9, 10, 12 and orange arrows for the six nonsquares. The walk ends at the real number
sqrt 13 = 3.6056. The program checks the end point and the squares.
"""

import cmath
import math

from mhb.figlib import FULL, figure

P = 13
SQ = sorted({a * a % P for a in range(1, P)})
assert SQ == [1, 3, 4, 9, 10, 12]
TERMS = [(1 if a in SQ else -1) * cmath.exp(2j * math.pi * a / P) for a in range(1, P)]
PTS = [0j]
for t in TERMS:
    PTS.append(PTS[-1] + t)
assert abs(PTS[-1] - math.sqrt(P)) < 1e-12

ALT = ("A walk of twelve arrows of length one in the plane, starting at the origin. Blue arrows are the terms with a "
       "square modulo 13 and orange arrows the terms with a nonsquare. The walk loops around and ends on the real "
       "axis at the square root of 13, about 3.606, marked with a dot.")


@figure("t1-rcp-gauss-sum", size=(FULL * 0.6, 2.4), alt=ALT)
def walk(c):
    xs = [z.real for z in PTS]
    ys = [z.imag for z in PTS]
    c.segment((min(xs) - 0.3, 0), (max(xs) + 0.6, 0), color="muted", width=0.4)
    c.segment((0, min(ys) - 0.3), (0, max(ys) + 0.3), color="muted", width=0.4)
    for a in range(1, P):
        p, q = PTS[a - 1], PTS[a]
        col = "series1" if a in SQ else "series2"
        c.arrow((p.real, p.imag), (q.real, q.imag), color=col, width=0.9)
    c.point((0, 0), color="ink", r=1.6)
    c.label((0, 0), "0", pos="below left", size="scriptsize")
    c.point((PTS[-1].real, 0), color="ink", r=2.0)
    c.label((PTS[-1].real, 0), r"\sqrt{13}", pos="below right", size="scriptsize")
