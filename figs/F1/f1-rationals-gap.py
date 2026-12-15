"""F1, Chapter 11, fig:rationals-gap. Rationals with square below 2 climb, rational upper bounds come down.

The lower chain starts at 1 and applies q -> 4q/(q^2 + 2); the upper chain starts at 2 and applies
b -> (b^2 + 2)/(2b). These are the two maps of the proof of prop:rationals-gap. The top line shows the first points
from 0.9 to 2.1 with the first two points of each chain; the bottom line zooms into [1.39, 1.43] and shows
the third points. The point where the chains would meet is the hollow circle:
it is not a rational number. The method: the program runs both maps with exact fractions and checks that the lower
points have square below 2 and increase, that the upper points have square above 2 and decrease, and that the fourth
lower point is 2 divided by the fourth upper point.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

lo, hi = [Fr(1)], [Fr(2)]
for _ in range(3):
    q, b = lo[-1], hi[-1]
    lo.append(4 * q / (q * q + 2))
    hi.append((b * b + 2) / (2 * b))
assert lo == [1, Fr(4, 3), Fr(24, 17), Fr(816, 577)] and hi == [2, Fr(3, 2), Fr(17, 12), Fr(577, 408)]
assert all(q * q < 2 for q in lo) and all(b * b > 2 for b in hi)
assert all(x < y for x, y in zip(lo, lo[1:])) and all(x > y for x, y in zip(hi, hi[1:]))
assert lo[3] == 2 / hi[3] and hi[3] - lo[3] < Fr(1, 10 ** 5)
ROOT = 1.41421356

ALT = ("Two number lines. The top line runs from 0.9 to 2.1. Coloured dots at 1 and 4/3 lie left of a hollow "
       "circle near 1.414; black dots at 3/2 and 2 lie right of it. The bottom line enlarges the "
       "part from 1.39 to 1.43: 24/17 on the left, 17/12 on the right and the hollow circle between them. Dashed "
       "lines join the ends of the enlarged part on the two lines.")

W = 5.2


def top(x):
    return (x - 0.9) / 1.2 * W


def bot(x):
    return (x - 1.39) / 0.04 * W


Y0, Y1 = 0.0, -1.0


@figure("f1-rationals-gap", size=(FULL, 1.75), alt=ALT)
def gap(c):
    c.segment((top(0.9) - 0.1, Y0), (top(2.1) + 0.1, Y0), color="ink", width=style.AXIS)
    c.segment((bot(1.39) - 0.1, Y1), (bot(1.43) + 0.1, Y1), color="ink", width=style.AXIS)
    for x in (1.0, 1.5, 2.0):
        c.tick((top(x), Y0), (0, 1))
    for x in (1.40, 1.41, 1.42):
        c.tick((bot(x), Y1), (0, 1))
        c.label((bot(x), Y1), f"{x:.2f}", pos="below", size="scriptsize", color="muted", gap=3)
    c.helper((top(1.39), Y0 - 0.05), (bot(1.39), Y1 + 0.05))
    c.helper((top(1.43), Y0 - 0.05), (bot(1.43), Y1 + 0.05))
    labels_lo = ["1", r"\tfrac43"]
    labels_hi = ["2", r"\tfrac32"]
    for q, lab in zip(lo[:2], labels_lo):
        c.point((top(float(q)), Y0), color="accent", r=1.8)
        c.label((top(float(q)), Y0), lab, pos="above", color="accent", size="footnotesize", gap=3)
    for b, lab in zip(hi[:2], labels_hi):
        c.point((top(float(b)), Y0), r=1.8)
        c.label((top(float(b)), Y0), lab, pos="above", size="footnotesize", gap=3)
    c.point((top(ROOT), Y0), hollow=True, r=2.0)
    c.point((bot(float(lo[2])), Y1), color="accent", r=1.8)
    c.label((bot(float(lo[2])), Y1), r"\tfrac{24}{17}", pos="above", color="accent", size="footnotesize", gap=3)
    c.point((bot(float(hi[2])), Y1), r=1.8)
    c.label((bot(float(hi[2])), Y1), r"\tfrac{17}{12}", pos="above", size="footnotesize", gap=3)
    c.point((bot(ROOT), Y1), hollow=True, r=2.0)
