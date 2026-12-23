"""N13, Chapter 10, fig:hos-van-der-corput. A phase with second derivative at least 1 and the interval of length 2 delta around c.

The phase is f(x) = (x - c)^2 / 2 + (x - c)^4 / 12. The program checks f'' >= 1 on [a, b] and |f'| >= delta outside the interval.
"""

from mhb.figlib import FULL, figure

A, B, C, DELTA = 0.0, 3.4, 1.5, 0.45
BASE = 0.35


def f(x):
    return BASE + (x - C) ** 2 / 2 + (x - C) ** 4 / 12


def slope(x):
    return (x - C) + (x - C) ** 3 / 3


XS = [A + (B - A) * i / 340 for i in range(341)]
assert all(1 + (x - C) ** 2 >= 1 for x in XS)
assert all(abs(slope(x)) >= DELTA for x in XS if abs(x - C) >= DELTA)
assert min(XS, key=f) == C or abs(min(XS, key=f) - C) < 0.01

ALT = ("A graph with the shape of a bowl over an interval from a to b. The lowest point is at c. A band around c is shaded and has the "
       "width 2 delta. On the parts on the left and on the right of the band the graph is steep.")


@figure("n13-hos-van-der-corput", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def lemma(c):
    top = 3.0
    c.region([(C - DELTA, 0), (C + DELTA, 0), (C + DELTA, top), (C - DELTA, top)])
    c.path([(A - 0.15, 0), (B + 0.15, 0)], color="ink", width=0.7)
    for x, tex in ((A, "a"), (C, "c"), (B, "b")):
        c.tick((x, 0))
        c.label((x, 0), tex, pos="below", gap=4)
    c.curve([(x, f(x)) for x in XS], color="accent", width=1.4)
    c.point((C, f(C)))
    c.label((B, f(B)), r"\varphi", pos="right")
    c.brace((C - DELTA, top + 0.05), (C + DELTA, top + 0.05), r"2\delta")
    c.label((0.52, 1.75), r"|\varphi'| \ge \delta", pos="center")
    c.label((2.45, 2.2), r"|\varphi'| \ge \delta", pos="center")
