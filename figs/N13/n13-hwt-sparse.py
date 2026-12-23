"""N13, Chapter 9, fig:hwt-sparse. A sparse family of eight dyadic intervals in [0, 1) in four generations.

E_Q is Q without the intervals of the next generation in Q. The program checks that all intervals are dyadic, that the sets E_Q are
disjoint and that each has at least half of the length of its interval.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

GEN = [[(Q(0), Q(1))], [(Q(0), Q(1, 4)), (Q(1, 2), Q(3, 4))], [(Q(0), Q(1, 16)), (Q(1, 8), Q(3, 16)), (Q(5, 8), Q(3, 4))],
       [(Q(1, 8), Q(5, 32)), (Q(11, 16), Q(3, 4))]]
ROWS = []
for k, row in enumerate(GEN):
    for a, b in row:
        size = b - a
        assert size.numerator == 1 and size.denominator & (size.denominator - 1) == 0 and (a / size).denominator == 1
        inner = [(x, y) for x, y in (GEN[k + 1] if k < 3 else []) if a <= x and y <= b]
        cuts, pieces = a, []
        for x, y in inner:
            if cuts < x:
                pieces.append((cuts, x))
            cuts = y
        if cuts < b:
            pieces.append((cuts, b))
        assert sum(y - x for x, y in pieces) >= size / 2
        ROWS.append((k, (a, b), pieces))
flat = sorted(p for _, _, ps in ROWS for p in ps)
assert len(ROWS) == 8 and all(p[1] <= q[0] for p, q in zip(flat, flat[1:]))

ALT = ("Four rows of intervals under each other. The first row is the whole interval from 0 to 1. The next rows have 2, 3 and 2 shorter "
       "intervals, each inside one of the row above. In each interval the parts that no interval of the next row covers are thick.")


@figure("n13-hwt-sparse", size=(FULL * 0.95, 1.7), aspect="auto", alt=ALT)
def sparse(c):
    c.view(-0.02, 1.02, -3.9, 0.4)
    for k, (a, b), pieces in ROWS:
        a, b = float(a), float(b)
        c.path([(a, -k), (b, -k)], color="ink", width=0.8)
        for x in (a, b):
            c.path([(x, -k - 0.14), (x, -k + 0.14)], color="ink", width=0.8)
        for x, y in pieces:
            c.path([(float(x) + 0.002, -k), (float(y) - 0.002, -k)], color="accent", width=3.2)
    for x, tex in ((0, "0"), (0.25, r"\tfrac14"), (0.5, r"\tfrac12"), (0.75, r"\tfrac34"), (1, "1")):
        c.path([(x, -3.4), (x, 0)], color="muted", width=0.4, dash="dashed")
        c.label((x, -3.4), tex, pos="below", size="scriptsize", gap=2)
