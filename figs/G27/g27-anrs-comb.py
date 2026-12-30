"""G27, Chapter 9, fig:anrs-comb. The comb space is not locally contractible at (0, 1).

The comb has the base [0, 1] x {0} and the teeth {x} x [0, 1] for x = 0 and x = 1/n, n = 1, ..., 12. The band U of the
points with y > 1/2 is shaded and a circle of radius 0.13 round c = (0, 1) stands for a small neighbourhood V. The
program checks that the tops (1/n, 1) inside the circle are those with n >= 8, five of the drawn teeth, and that the
tops of different teeth lie in different path components of U, since U is a union of disjoint vertical segments.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N = 12
TEETH = [Fr(0)] + [Fr(1, n) for n in range(1, N + 1)]
R = Fr(13, 100)
IN_V = [n for n in range(1, N + 1) if Fr(1, n) < R]
assert IN_V == [8, 9, 10, 11, 12]
# U is the union of the segments {x} x (1/2, 1] over the teeth x; they are pairwise disjoint and closed in U.
assert len(set(TEETH)) == len(TEETH)

ALT = ("A comb: a horizontal base from 0 to 1 and thirteen vertical teeth of height 1, one at 0 and the others at 1, "
       "1/2, 1/3 and so on up to 1/12, crowding towards the left. The upper half of the picture, above height one half, "
       "is shaded as the band U. A small circle round the top of the left tooth, the point c, holds the tops of the "
       "five teeth nearest to it.")


@figure("g27-anrs-comb", size=(FULL * 0.75, 2.3), panels=1, alt=ALT)
def plot(c):
    c.region([(-0.04, 0.5), (1.04, 0.5), (1.04, 1.04), (-0.04, 1.04)], color="accent")
    c.segment((-0.04, 0.5), (1.04, 0.5), color="muted", width=0.5, dash="dashed")
    c.segment((0, 0), (1, 0), color="ink", width=1.0)
    for x in TEETH:
        c.segment((float(x), 0), (float(x), 1), color="ink", width=0.9 if x else 1.3)
    c.circle((0, 1), float(R), color="accent", width=0.9)
    c.point((0, 1), "c", pos="above left", size="footnotesize")
    c.label((1.04, 0.77), "U", pos="right", size="footnotesize", color="accent")
    c.label((0, 0.25), "P", pos="left", size="footnotesize")
    c.label((0, 0), "0", pos="below", size="scriptsize")
    c.label((1, 0), "1", pos="below", size="scriptsize")
    for n in (2, 3):
        c.label((1 / n, 0), rf"\tfrac1{n}", pos="below", size="scriptsize")
    c.view(-0.25, 1.2, -0.15, 1.18)
