"""N9, Chapter 2, fig:pfo-ages. The life lines of a population in the (a, t) plane.

Each line t = a + c is the set of individuals born at the time c. For c > 0 it starts on the t axis (a birth), for c < 0 on
the a axis (someone alive at the time 0). The program checks where each line starts and that t - a is constant on it.
"""

from mhb.figlib import FULL, figure

AMAX, TMAX = 5.0, 3.4
LINES = []
for i in range(-9, 7):
    c0 = i / 2
    start = (0.0, c0) if c0 >= 0 else (-c0, 0.0)
    s = min(AMAX - start[0], TMAX - start[1])
    end = (start[0] + s, start[1] + s)
    assert abs((end[1] - end[0]) - c0) < 1e-12 and min(start) == 0
    LINES.append((c0, start, end))

ALT = ("The quarter plane with the age a to the right and the time t upward. Parallel lines rise with slope 1. Those below "
       "the thick diagonal start at marked points on the a axis, those above it at marked points on the t axis.")


@figure("n9-pfo-ages", size=(FULL * 0.62, 2.3), alt=ALT)
def ages(c):
    c.axes(0, AMAX + 0.2, 0, TMAX + 0.2, xlabel="a", ylabel="t", xticks=[], yticks=[], over=0.25, zero="")
    for c0, p, q in LINES:
        col = "ink" if c0 == 0 else "series2" if c0 > 0 else "series1"
        c.segment(p, q, color=col, width=1.6 if c0 == 0 else 0.8)
        if c0:
            c.point(p, color=col, r=1.5)
    c.label((TMAX, TMAX), "a = t", pos="above", size="scriptsize", gap=4)
    c.text((2.5, 0), "initial population", pos="below", size="scriptsize", color="series1")
    c.text((0, 1.7), "births", pos="left", size="scriptsize", color="series2")
