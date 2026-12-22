"""T2, Chapter 5, fig:geon-bound. The Minkowski bound of the quadratic fields with |d| <= 200.

The program lists the fundamental discriminants, computes M_K = (n!/n^n) (4/pi)^r2 sqrt |d| with n = 2, and checks the
values 2.847, 3.053 and 3.162 of the text and which fields lie below the line 2.
"""

import math

from mhb.figlib import WIDE, figure

LIMIT = 200


def squarefree(n):
    return all(n % (k * k) for k in range(2, math.isqrt(abs(n)) + 1))


def fundamental(d):
    if d in (0, 1):
        return False
    if d % 4 == 1:
        return squarefree(d)
    return d % 4 == 0 and (d // 4) % 4 in (2, 3) and squarefree(d // 4)


def bound(d):
    return 0.5 * math.sqrt(abs(d)) * (4 / math.pi if d < 0 else 1)


D = [d for d in range(-LIMIT, LIMIT + 1) if fundamental(d)]
assert [d for d in D if abs(d) <= 13] == [-11, -8, -7, -4, -3, 5, 8, 12, 13]
assert [round(bound(d), 3) for d in (-20, -23, 40)] == [2.847, 3.053, 3.162]
BELOW = [d for d in D if bound(d) < 2]
assert BELOW == [-8, -7, -4, -3, 5, 8, 12, 13]

ALT = ("Two curves of the shape of a square root over the axis of |d| from 0 to 200. The upper one, for imaginary fields, "
       "ends at 9.0, and the lower one, for real fields, ends at 7.1. Each carries a dot for each field. A dashed "
       "horizontal line is at the height 2.")


@figure("t2-geon-bound", size=(WIDE * 1.1, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, LIMIT, 0, 9, xlabel=r"\lvert d \rvert", ylabel="M_K", xticks=[50, 100, 150, 200], yticks=[2, 4, 6, 8],
           over=0.6)
    for s, col in ((-1, "accent"), (1, "ink")):
        c.path([(t * t, bound(s * t * t)) for t in (math.sqrt(LIMIT) * k / 60 for k in range(61))], color=col, width=0.6)
    for d in D:
        c.point((abs(d), bound(d)), color="accent" if d < 0 else "ink", hollow=d > 0, r=1.5)
    c.segment((0, 2), (LIMIT, 2), color="muted", width=0.6, dash="dashed")
    c.text((112, bound(-112)), "imaginary", pos="above left", color="accent", size="footnotesize", gap=5)
    c.text((130, bound(130)), "real", pos="below right", size="footnotesize", gap=5)
