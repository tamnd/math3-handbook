"""A14, Chapter 8, fig:mlc-product. A pair (a, c) in theta o phi through b, and the second path through d with the
phi-step first. Checked on the group Z/6 with theta = mod 2 and phi = mod 3: for all a theta b phi c, the element
d = a - b + c gives a phi d theta c."""

from mhb.figlib import figure

N = 6
for a in range(N):
    for b in range(N):
        for c in range(N):
            if (a - b) % 2 == 0 and (b - c) % 3 == 0:
                d = (a - b + c) % N
                assert (a - d) % 3 == 0 and (d - c) % 2 == 0

ALT = ("Four points: a on the left, c on the right, b above the middle and d below it. Solid arrows go from a to b, "
       "marked theta, and from b to c, marked phi. Dashed arrows go from a to d, marked phi, and from d to c, marked "
       "theta.")


@figure("a14-mlc-product", size=(3.0, 1.4), alt=ALT)
def product(c):
    a, b, cc, d = (0, 0), (1.2, 0.6), (2.4, 0), (1.2, -0.6)
    c.arrow(a, b, color="series1", label=r"\theta", pos="above left", at=0.5)
    c.arrow(b, cc, color="series2", label=r"\varphi", pos="above right", at=0.5)
    c.arrow(a, d, color="series2", dash="dashed", label=r"\varphi", pos="below left", at=0.5)
    c.arrow(d, cc, color="series1", dash="dashed", label=r"\theta", pos="below right", at=0.5)
    c.point(a, label="a", pos="left", r=1.8)
    c.point(b, label="b", pos="above", r=1.8)
    c.point(cc, label="c", pos="right", r=1.8)
    c.point(d, label="d", pos="below", r=1.8)
