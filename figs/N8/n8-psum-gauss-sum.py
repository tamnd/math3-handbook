"""N8, Chapter 7, fig:psum-gauss-sum. The partial sums of the quadratic Gauss sum for p = 5 and p = 13.

The path starts at 0 and takes the unit steps e^{2 pi i n^2/p} for n = 0, 1, ..., p - 1. The program checks that it
ends at sqrt(5) = 2.2361 and sqrt(13) = 3.6056 on the real axis, and that the steps for n and p - n are equal.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def path(p):
    steps = [cmath.exp(2j * math.pi * (n * n % p) / p) for n in range(p)]
    assert all(abs(steps[n] - steps[p - n]) < 1e-12 for n in range(1, p))
    out = [0j]
    for s in steps:
        out.append(out[-1] + s)
    assert abs(out[-1] - math.sqrt(p)) < 1e-12
    return [(z.real, z.imag) for z in out]


assert round(math.sqrt(5), 4) == 2.2361 and round(math.sqrt(13), 4) == 3.6056

ALT = ("Two panels in the complex plane, each with a path of unit steps that starts at 0. Left, for p = 5: five steps, "
       "one along the real axis, one up, two down to the right across the real axis, and one up again, ending on "
       "the real axis at the square root of 5. Right, for p = 13: thirteen steps that wander above and below the "
       "real axis and end on it at the square root of 13. The first step lies along the real axis, and the rest of "
       "each path is unchanged by a half turn.")


@figure("n8-psum-gauss-sum", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="equal", alt=ALT)
def gauss(left, right):
    for c, p, end, box, cap in ((left, 5, r"\sqrt5", (-0.4, 2.9, -1.2, 1.2), "$p = 5$"),
                                (right, 13, r"\sqrt{13}", (-0.6, 5.2, -2.1, 2.1), "$p = 13$")):
        pts = path(p)
        assert all(box[0] < x < box[1] and box[2] < y < box[3] for x, y in pts)
        # the turn by 180 degrees about the middle of the path from 1 to sqrt(p)
        m = 1 + math.sqrt(p)
        rest = pts[1:]
        assert all(abs(m - a[0] - b[0]) + abs(a[1] + b[1]) < 1e-12 for a, b in zip(rest, reversed(rest)))
        c.axes(*box, xlabel="", ylabel="", xticks=[1, 2] if p == 5 else [2, 4], yticks=[-1, 1],
               over=0.15, zero="")
        c.polyline(pts, color="series1", width=0.9)
        for q in pts[1:-1]:
            c.point(q, r=1.1, color="series1")
        c.point(pts[0], r=1.6)
        c.point(pts[-1], r=2.0, color="series2")
        c.label(pts[-1], end, pos="above right", size="scriptsize", color="series2", gap=4)
        c.caption = cap
