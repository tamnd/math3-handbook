"""F3, Chapter 6, fig:crd-pairing. Cantor's pairing function on omega x omega.

The pairs are listed diagonal by diagonal: the diagonal x + y = d holds d + 1 pairs, and the place of (x, y) is
d(d + 1)/2 + y. The program computes the places on the triangle x + y <= 4 and checks that they are 0 to 14 in turn.
"""

from mhb.figlib import FULL, figure

D = 4


def cantor(x, y):
    d = x + y
    return d * (d + 1) // 2 + y


PTS = sorted(((x, y) for x in range(D + 1) for y in range(D + 1) if x + y <= D), key=lambda p: cantor(*p))
assert [cantor(*p) for p in PTS] == list(range(len(PTS))) == list(range(15))

ALT = ("Dots for the pairs (x, y) with x + y at most 4, x to the right and y upward. A path in the accent colour runs "
       "along each diagonal from the x-axis up to the y-axis, then jumps to the start of the next diagonal. Each dot "
       "carries its place, from 0 at the corner to 14 at (0, 4).")


@figure("f3-crd-pairing", size=(FULL * 0.5, 2.4), alt=ALT)
def pairing(c):
    c.path(PTS, color="accent", width=0.7)
    for x, y in PTS:
        c.point((x, y), r=1.6)
        # a jump line passes above right of 4 and 8, so those two go below left
        side = "below left" if cantor(x, y) in (4, 8) else "above right"
        c.label((x, y), str(cantor(x, y)), pos=side, size="scriptsize", gap=1.2)
    for i in range(D + 1):
        c.label((i, -0.3), str(i), pos="below", size="footnotesize")
        c.label((-0.3, i), str(i), pos="left", size="footnotesize")
    c.label((D + 0.4, -0.45), "x", pos="right", size="footnotesize")
    c.label((-0.45, D + 0.4), "y", pos="above", size="footnotesize")
