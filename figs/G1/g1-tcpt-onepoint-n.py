"""G1, Chapter 5, fig:tcpt-onepoint-n. The one-point compactification of N and the subspace {1/n} u {0} of R.

Top: the points 0, 1, ..., 6 of N, evenly spaced, then dots, then the added point infinity. Bottom: the points
1/(n + 1) of R for n = 0, ..., NB and the point 0, with the unit stretched by SX. In each row the shaded part is the
open set about the added point that the map n -> 1/(n + 1), infinity -> 0 matches: {infinity} u {n >= M} above, and
[0, 1/M) below. The program checks on n < 500 that the map sends {n >= M} onto the points of L in
(0, 1/M), and that it is injective.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

SX, NB, M = 5.0, 40, 4
L = [Fraction(1, n + 1) for n in range(500)]
assert len(set(L)) == len(L)
assert {L[n] for n in range(M, 500)} == {t for t in L if 0 < t < Fraction(1, M)}
ALT = ("Two rows. Top row: dots for 0, 1, 2 up to 6, evenly spaced, then three small dots and a point labelled "
       "infinity at the right; the dots from 4 on and infinity sit in a shaded band. Bottom row: a number line from "
       "0 to 1 with dots at 1, 1/2, 1/3 and so on crowding towards 0; the points 0 and 1/5, 1/6 and so on sit in a "
       "shaded band at the left.")


@figure("g1-tcpt-onepoint-n", size=(FULL * 0.9, 1.6), alt=ALT)
def onepoint(c):
    c.view(-0.4, SX + 0.4, -1.55, 0.6)
    step = 0.6
    c.rounded_rect(step * M - 0.2, -0.18, SX + 0.2, 0.22, 0.15, color=None, fill="accent!15")
    for n in range(7):
        c.point((step * n, 0), r=1.6, color="accent" if n >= M else "ink")
        c.label((step * n, 0), str(n), pos="below", size="scriptsize", gap=4)
    for x in (4.45, 4.6, 4.75):
        c.point((x, 0), r=0.6, color="muted")
    c.point((SX, 0), r=1.8, color="accent")
    c.label((SX, 0), r"\infty", pos="below", size="scriptsize", gap=4, color="accent")
    y = -1.1
    c.region([(-0.15, y - 0.18), (SX / (M + 1) + 0.1, y - 0.18), (SX / (M + 1) + 0.1, y + 0.22),
              (-0.15, y + 0.22)], color="accent", k=0.85)
    c.segment((0, y), (SX, y), color="light", width=0.5)
    for n in range(NB):
        c.point((SX / (n + 1), y), r=1.4 if n < 12 else 0.8, color="accent" if n >= M else "ink")
    for n in range(4):
        c.label((SX / (n + 1), y), "1" if n == 0 else r"\tfrac{1}{%d}" % (n + 1), pos="below", size="scriptsize",
                gap=4)
    c.point((0, y), r=1.8, color="accent")
    c.label((0, y), "0", pos="below", size="scriptsize", gap=4, color="accent")
