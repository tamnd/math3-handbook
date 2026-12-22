"""D5, Chapter 1, fig:chan-channels. The binary symmetric channel and the binary erasure channel on one bit.

Each panel has the input letters on the left and the output letters on the right, with an arrow for each transition
of positive probability, labelled by that probability. The program stores the two transition tables of def:chan-bsc
and checks that each row adds up to 1 for a sample value of p, and that the BSC table is symmetric.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

P = Fraction(1, 10)
BSC = {0: {0: 1 - P, 1: P}, 1: {0: P, 1: 1 - P}}
BEC = {0: {0: 1 - P, "?": P}, 1: {1: 1 - P, "?": P}}
assert all(sum(r.values()) == 1 for r in list(BSC.values()) + list(BEC.values()))
assert BSC[0][1] == BSC[1][0]

ALT = ("Two diagrams side by side. Left: the inputs 0 and 1 on the left, the outputs 0 and 1 on the right. "
       "Horizontal arrows 0 to 0 and 1 to 1 carry 1 - p, and crossing arrows 0 to 1 and 1 to 0 carry p. Right: the "
       "inputs 0 and 1, the outputs 0, ? and 1. Arrows 0 to 0 and 1 to 1 carry 1 - p, and arrows from 0 and from 1 "
       "to the middle output ? carry p.")


def node(c, p, text, side):
    c.point(p, color="ink", r=2.0)
    c.label(p, text, pos=side, size="footnotesize")


@figure("d5-chan-channels", size=(FULL, 1.8), panels=2, alt=ALT)
def channels(a, b):
    L, R = 0.0, 3.0
    for c, outs, table in ((a, {0: 2.0, 1: 0.0}, BSC), (b, {0: 2.0, "?": 1.0, 1: 0.0}, BEC)):
        ins = {0: 2.0, 1: 0.0}
        for x, yx in ins.items():
            node(c, (L, yx), str(x), "left")
        for y, yy in outs.items():
            node(c, (R, yy), str(y), "right")
        for x, row in table.items():
            for y, pr in row.items():
                p0, p1 = (L + 0.12, ins[x]), (R - 0.12, outs[y])
                same = x == y
                c.arrow(p0, p1, color="ink" if same else "accent", width=0.8)
                t = 0.5 if same else (0.3 if x == 0 else 0.7)
                mid = (p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1]))
                c.label(mid, "1 - p" if same else "p", pos="above" if same else ("above right" if x == 0 else "below right"),
                        size="footnotesize")
    a.caption = "binary symmetric channel"
    b.caption = "binary erasure channel"
