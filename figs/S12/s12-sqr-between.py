"""S12, Chapter 7, fig:sqr-between. Why the square root of 40 lies between 6 and 7: (a) three squares with a common
corner on a grid of unit squares, with the areas 36, 40 and 49; (b) two number lines, the areas 36, 40 and 49 on
the top line and their square roots 6, sqrt(40) and 7 on the bottom line.

Method: the code finds n = 6 with n^2 <= 40 < (n + 1)^2 by counting up (root_between of the kit). The middle square
has the side 40 ** 0.5, and the code checks that its side lies strictly between the two others.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import LIGHT, MID, root_between, ruler, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A = 40
N = root_between(A)
R = A ** 0.5
assert N == 6 and N * N < A < (N + 1) ** 2 and N < R < N + 1


@figure("s12-sqr-between", size=(WIDE, 2.6), panels=2, share=False, alt="Left: on a grid, a square of area 49, inside it a shaded square of area 40, and inside that a square of area 36, all with the same corner. Right: a number line with 36, 40 and 49 above a number line with 6, the square root of 40 and 7.")
def between(a, b):
    square(a, 0, 0, N + 1, fill="white", grid=1.0)
    square(a, 0, 0, R, fill=MID)
    square(a, 0, 0, N, fill=LIGHT, grid=1.0)
    a.label((N / 2, N / 2), "36", pos="center", size="large", halo=True)
    a.segment((N + 0.8, N + 0.8), (N + 1.6, N + 0.8), color="muted")
    a.label((N + 1.6, N + 0.8), "49", pos="right")
    a.segment((R - 0.15, N - 0.6), (N + 1.6, N - 0.6), color="accent")
    a.label((N + 1.6, N - 0.6), "40", pos="right", color="accent")
    a.label((N / 2, 0), "6", pos="below")
    a.label((N + 0.5, 0), "7", pos="below")

    def sx(v):
        return (v - 34) * 0.4

    ruler(b, sx(34), sx(51), 1.6, [sx(36), sx(A), sx(49)], ["36", "40", "49"], above=True)
    b.text((sx(51) + 0.2, 1.6), "area", pos="right")

    def rx(v):
        return sx(36) + (v - N) * (sx(49) - sx(36))

    ruler(b, sx(34), sx(51), 0.0, [rx(N), rx(R), rx(N + 1)], ["6", r"\sqrt{40}", "7"])
    b.text((sx(51) + 0.2, 0.0), "side", pos="right")
    a.caption = "three squares"
    b.caption = "areas and sides"
    for v, r in ((36, N), (A, R), (49, N + 1)):
        b.arrow((sx(v), 1.48), (rx(r), 0.12), color="accent" if v == A else "muted")
