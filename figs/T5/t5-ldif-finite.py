"""T5, Chapter 8, fig:ldif-finite. The quadratic and cubic fields that are unramified outside 2 and 3, by log |d_E|.

The quadratic discriminants are computed. The cubic ones come from the polynomials of the table in the text: the
discriminant of each polynomial is the field discriminant times a square.
"""

import math

from mhb.figlib import FULL, figure

QUADRATIC = sorted(c if c % 4 == 1 else 4 * c for c in (-1, 2, -2, 3, -3, 6, -6))
assert QUADRATIC == [-24, -8, -4, -3, 8, 12, 24]
TABLE = [(81, -3, -1), (-108, 0, -2), (-216, 3, -2), (-243, 0, -3), (-324, -3, -4), (-648, -3, -10), (-972, 0, -6),
         (-972, 0, -12), (1944, -9, -6)]
for d, a, b in TABLE:
    q, r = divmod(-4 * a ** 3 - 27 * b ** 2, d)
    assert r == 0 and q > 0 and math.isqrt(q) ** 2 == q
CUBIC = [d for d, _, _ in TABLE]


def bound(n):
    c2, c3 = int(math.log2(n) + 1e-9), int(math.log(n, 3) + 1e-9)
    return 2 ** (n * (1 + c2) - 1) * 3 ** (n * (1 + c3) - 1)


assert bound(2) == 24 and bound(3) == 7776

ALT = ("Two lines with points at log |d|. On the first are the quadratic fields: 8, 12 and 24 above, -3, -4, -8 and -24 "
       "below, and a mark at 24. On the second are the cubic fields: 81 and 1944 above, -108, -216, -243, -324, -648 and "
       "two points for -972 below, and a mark at 7776.")

PLACE = {-216: (0.6, "left"), -243: (1.15, "below"), -324: (0.6, "right"), -3: (0.6, "left"), -4: (0.6, "right")}


@figure("t5-ldif-finite", size=(FULL, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.0, 9.55, -2.1, 5.15)
    for y0, n, fields in ((3.55, 2, QUADRATIC), (0.35, 3, CUBIC)):
        c.segment((0.75, y0), (9.3, y0), color="ink", width=0.7)
        c.label((0.6, y0), str(n), pos="left", size="footnotesize", gap=0)
        x = math.log(bound(n))
        c.segment((x, y0 - 0.32), (x, y0 + 0.32), color="ink", width=1.4)
        if n == 3:
            c.label((x, y0 + 0.45), str(bound(n)), pos="above", size="scriptsize", color="muted", gap=0)
        seen = {}
        for d in fields:
            k = seen[d] = seen.get(d, 0) + 1
            depth, pos = PLACE.get(d, (0.6, "above" if d > 0 else "below"))
            y = y0 + depth + 0.35 * (k - 1) if d > 0 else y0 - depth - 0.35 * (k - 1)
            x = math.log(abs(d))
            c.segment((x, y0), (x, y), color="muted", width=0.6)
            c.point((x, y), color="accent")
            if k == fields.count(d):
                off = {"above": (0, 0.16), "below": (0, -0.16), "left": (-0.09, 0), "right": (0.09, 0)}[pos]
                c.label((x + off[0], y + off[1]), str(d), pos=pos, size="scriptsize", gap=0)
