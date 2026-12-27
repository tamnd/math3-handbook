"""N23, Chapter 10, fig:lopc-monotone. The function 1/(s + 1) and its first three derivatives."""

import math

from mhb.figlib import FULL, figure


def der(n, s):
    return (-1) ** n * math.factorial(n) / (s + 1) ** (n + 1)


for _n in range(3):
    assert abs((der(_n, 1.001) - der(_n, 0.999)) / 0.002 - der(_n + 1, 1)) < 1e-4

ALT = ("Four curves for s from 0 to 3 and a thin line at the height 0. Two of the curves are above the line and fall towards it "
       "from the heights 1 and 2. Two are below the line and rise towards it from minus 1 and minus 6.")


@figure("n23-lopc-monotone", size=(FULL * 0.8, 3.0), aspect="auto", alt=ALT)
def monotone(c):
    c.axes(0, 3, -6, 2.4, xlabel="s", ylabel="", xticks=[1, 2, 3], yticks=[-6, -4, -2, 0, 1, 2], over=0.12, zero="",
           origin=(0, -6))
    c.segment((0, 0), (3, 0), color="muted", width=0.6)
    marks = ((0, "F", "series1", 0.25, "below"), (1, "F'", "series2", 0.45, "below"), (2, "F''", "series3", 0.3, "above right"),
             (3, "F'''", "series4", 0.3, "right"))
    for n, tex, col, s, pos in marks:
        c.path([(3 * j / 200, der(n, 3 * j / 200)) for j in range(201)], color=col, width=1.4)
        c.label((s, der(n, s)), tex, pos=pos, size="footnotesize", color=col, gap=4)
