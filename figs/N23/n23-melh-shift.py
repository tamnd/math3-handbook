"""N23, Chapter 11, fig:melh-shift. The rectangle in the proof of the theorem that goes from poles to an expansion."""

from mhb.figlib import FULL, figure, tint

A, B, C, M, T = 0.0, 1.2, 0.6, 2.6, 1.7
POLES = ((0, 0), (-1, 0), (-1.7, 0.9), (-1.7, -0.9))
assert A < C < B and all(-M < x <= A and abs(y) < T for x, y in POLES)

ALT = ("A plane with a shaded vertical strip at the right. A vertical line with an arrow up goes through the strip at c. A "
       "second vertical line is at minus M on the left. Two dashed horizontal segments at the heights T and minus T join the two "
       "lines to a rectangle. Four crosses lie in the rectangle: at 0, on the negative axis, and one pair above and below the "
       "axis.")


@figure("n23-melh-shift", size=(FULL * 0.8, 2.5), alt=ALT)
def shift(c):
    y = 2.2
    c.view(-3.7, 2.2, -y, y)
    c.path([(A, -y), (B, -y), (B, y), (A, y)], color=None, closed=True, fill=tint("series1", 0.85), layer=1)
    c.segment((-3.7, 0), (2.2, 0), color="muted", width=0.5)
    for x, col, name in ((C, "series1", "c"), (-M, "series3", "-M")):
        c.segment((x, -y), (x, y), color=col, width=1.4)
        c.path([(x, 0.45), (x, 0.85)], color=col, width=1.4, arrow="->")
        c.label((x, 0), name, pos="below right" if x > 0 else "below left", size="footnotesize", gap=3)
    for s, name in ((1, "T"), (-1, "-T")):
        c.segment((-M, s * T), (C, s * T), color="muted", width=0.9, dash="dashed")
        c.label((C, s * T), name, pos="right", size="footnotesize", gap=4)
    e = 0.1
    for px, py in POLES:
        c.segment((px - e, py - e), (px + e, py + e), color="series2", width=1.4)
        c.segment((px - e, py + e), (px + e, py - e), color="series2", width=1.4)
