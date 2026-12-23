"""G13, Chapter 12, fig:fop-sheaf. Three elements that agree on the overlaps, and the element that they glue to."""

from math import sin

from mhb.figlib import FULL, figure

COVER = [(0.0, 2.0), (1.4, 3.4), (2.8, 4.8)]       # the open sets T_1, T_2, T_3
END, AT = 4.8, 7.4                                 # the length of T, and the left end of the right picture
LIFT = [0.0, 0.42, 0.0]                            # the pieces are drawn at different heights


def value(x):
    return 2.3 + 0.42 * sin(1.5 * x)


assert all(a[1] > b[0] for a, b in zip(COVER, COVER[1:], strict=False)) and COVER[0][1] < COVER[2][0]
ALT = ("Left, a segment T with three overlapping intervals T1, T2 and T3 under it, and three pieces of a curve above them. "
       "Over the two overlaps the pieces have the same shape. An arrow leads to the right picture, where one curve lies "
       "over the whole segment T.")


@figure("g13-fop-sheaf", size=(FULL, 1.9), alt=ALT)
def sheaf(c):
    for i, ((a, b), up) in enumerate(zip(COVER, LIFT, strict=True)):
        c.curve([(a + (b - a) * k / 60, value(a + (b - a) * k / 60) + up) for k in range(61)], color="accent", width=1.6)
        y = 0.55 if i != 1 else 0.2
        c.segment((a, y), (b, y), color="ink", width=1.4)
        c.label(((a + b) / 2, y), f"T_{i + 1}", pos="below", gap=4, size="footnotesize")
        c.label(((a + b) / 2, value((a + b) / 2) + up), rf"\xi_{i + 1}", pos="above", gap=5, color="accent")
    for (_, b), (a, _) in zip(COVER, COVER[1:], strict=False):
        c.region([(a, 0.75), (b, 0.75), (b, 1.55), (a, 1.55)], color="accent", k=0.85)
    c.segment((0, 1.15), (END, 1.15), color="ink", width=1.4)
    c.label((0, 1.15), "T", pos="left", gap=4)
    c.arrow((5.4, 1.9), (6.8, 1.9))
    c.curve([(AT + END * k / 120, value(END * k / 120)) for k in range(121)], color="accent", width=1.6)
    c.segment((AT, 1.15), (AT + END, 1.15), color="ink", width=1.4)
    c.label((AT + END / 2, value(END / 2)), r"\xi", pos="above", gap=5, color="accent")
    c.label((AT + END, 1.15), "T", pos="right", gap=4)
