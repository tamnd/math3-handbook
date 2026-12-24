"""T8, Chapter 2, fig:dcfr-tails. The partial quotients of sqrt 2 and of (3 + sqrt 2)/7, with their common tail.

The program computes the partial quotients of both quadratic numbers with exact integer arithmetic, and checks that the
second list from index 3 on equals the first list.
"""

from math import isqrt

from mhb.figlib import WIDE, figure, tint


def quotients(p, q, d, n):
    """The first n partial quotients of (p + sqrt d)/q, where q divides d - p^2."""
    assert (d - p * p) % q == 0
    out = []
    for _ in range(n):
        a = (p + isqrt(d)) // q if q > 0 else (-p - isqrt(d) - 1) // -q
        out.append(a)
        p = a * q - p
        q = (d - p * p) // q
    return out


TOP = quotients(0, 1, 2, 12)
BOTTOM = quotients(3, 7, 2, 12)
assert TOP == [1] + [2] * 11 and BOTTOM == [0, 1, 1, 1] + [2] * 8
assert TOP[:9] == BOTTOM[3:12]
COLS = 9

ALT = ("Two rows of boxes. The upper row, for the square root of 2, holds 1 and then only 2. The lower row, for (3 + "
       "square root of 2)/7, holds 0, 1, 1, 1 and then only 2. The rows are shifted so that the boxes of the common part, which are "
       "shaded, stand one below the other.")


@figure("t8-dcfr-tails", size=(WIDE, 1.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.6, COLS + 0.6, -2.2, 1.4)
    for row, (nums, shift, name) in enumerate(((TOP, 3, r"\sqrt2"), (BOTTOM, 0, r"\tfrac{3+\sqrt2}{7}"))):
        y = -1.6 * row
        c.label((-0.4, y), name, pos="left", size="small")
        for i in range(COLS - shift):
            x = i + shift
            a = nums[i]
            fill = tint("series1", 18) if x >= 3 else None
            c.path([(x, y - 0.42), (x + 0.86, y - 0.42), (x + 0.86, y + 0.42), (x, y + 0.42)], closed=True,
                   color="series1" if x >= 3 else "muted", width=0.6, fill=fill)
            c.label((x + 0.43, y), str(a), pos="center", size="small")
        c.label((COLS + 0.1, y), r"\cdots", pos="right", size="small")
    for x in range(3, COLS):
        c.segment((x + 0.43, -0.52), (x + 0.43, -1.08), color="series1", width=0.6)
