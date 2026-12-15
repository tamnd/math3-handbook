"""N3, Chapter 9, fig:baire-cantor-nowhere-dense.

Top row: the intervals of the fifth stage of the Cantor set C on [0, 1], and the ball B(1/4, 0.06) =
(0.19, 0.31) about the point 1/4 of C. Bottom row: the part of the top row in the window [0.17, 0.33], enlarged.
The ball contains the gap (7/27, 8/27) of the third stage, an open interval that misses C.

The method: the program builds the stages exactly with fractions, checks that 1/4 lies in each stage, and checks
that the gap lies inside the ball and misses the fifth stage.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

STAGE = [(F(0), F(1))]
for _ in range(5):
    STAGE = [p for a, b in STAGE for p in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
A, R = F(1, 4), F(6, 100)
GAP = (F(7, 27), F(8, 27))
assert any(a <= A <= b for a, b in STAGE)
assert A - R < GAP[0] and GAP[1] < A + R
assert all(b <= GAP[0] or a >= GAP[1] for a, b in STAGE)
W0, W1 = 0.17, 0.33


def zoom(x):
    return (x - W0) / (W1 - W0)


ALT = ("Two rows of short black bars. The top row shows the Cantor set on the interval from 0 to 1 at its fifth "
       "stage, with a shaded ball around the point 1/4. Dashed lines lead from the ends of a window around the "
       "ball to the bottom row, which enlarges that window. In the bottom row the ball is a shaded band, and "
       "inside it lies a gap of the Cantor set, marked in a stronger shade.")


@figure("n3-baire-cantor-nowhere-dense", size=(FULL * 0.8, 1.5), aspect="auto", alt=ALT)
def cantor(c):
    c.view(-0.04, 1.04, -0.35, 1.3)
    top, bot = 1.0, 0.0
    c.region([(float(A - R), top - 0.12), (float(A + R), top - 0.12), (float(A + R), top + 0.12),
              (float(A - R), top + 0.12)], color="accent", k=0.75)
    for a, b in STAGE:
        c.segment((float(a), top), (float(b), top), color="ink", width=2.2)
    c.point((0.25, top), color="accent", r=1.3)
    c.label((0, top), "0", pos="left", size="footnotesize")
    c.label((1, top), "1", pos="right", size="footnotesize")
    c.label((0.25, top + 0.1), "B(1/4, 0.06)", pos="above", size="footnotesize")
    c.segment((W0, top - 0.15), (0, bot + 0.15), color="muted", width=0.4, dash="dashed")
    c.segment((W1, top - 0.15), (1, bot + 0.15), color="muted", width=0.4, dash="dashed")
    c.region([(zoom(float(A - R)), bot - 0.12), (zoom(float(A + R)), bot - 0.12),
              (zoom(float(A + R)), bot + 0.12), (zoom(float(A - R)), bot + 0.12)], color="accent", k=0.75)
    c.region([(zoom(float(GAP[0])), bot - 0.12), (zoom(float(GAP[1])), bot - 0.12),
              (zoom(float(GAP[1])), bot + 0.12), (zoom(float(GAP[0])), bot + 0.12)], color="accent", k=0.35)
    for a, b in STAGE:
        lo, hi = max(float(a), W0), min(float(b), W1)
        if lo < hi:
            c.segment((zoom(lo), bot), (zoom(hi), bot), color="ink", width=2.2)
    c.point((zoom(0.25), bot), color="accent", r=1.3)
    c.label((zoom(0.25), bot - 0.12), "1/4", pos="below", size="footnotesize")
    c.label((zoom(float(sum(GAP) / 2)), bot - 0.12), "\\text{gap}", pos="below", size="footnotesize")
