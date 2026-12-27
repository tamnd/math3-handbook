"""N23, Chapter 10, fig:lopc-lerch. The points s_0 + n l and the powers x^n, n = 1, 2, 3, 6."""

import math

from mhb.figlib import FULL, figure

ELL = 0.8
S0 = (0.7, 1.0)

ALT = ("Left: the plane of s with a shaded half-plane that begins a little to the left of the imaginary axis. Seven points "
       "lie on a horizontal line in it at equal distances. The first is s0. Right: four curves from the lower left corner to the upper "
       "right corner of a square. The first is the diagonal, and the others hang lower and lower below it.")

assert all(abs(math.exp(-n * ELL * 0.9) - math.exp(-ELL * 0.9) ** n) < 1e-15 for n in range(1, 7))


@figure("n23-lopc-lerch", size=(FULL * 0.95, 2.6), alt=ALT, panels=2, share=False)
def lerch(left, right):
    c = left
    x0, x1, y = -1.1, 6.2, 2.2
    c.view(x0, x1, -y, y)
    c.path([(-0.35, -y), (x1, -y), (x1, y), (-0.35, y)], color=None, closed=True, fill="series1!12", layer=1)
    c.segment((-0.35, -y), (-0.35, y), color="series1", width=1.0)
    c.segment((x0, 0), (x1, 0), color="muted", width=0.5)
    c.segment((0, -y), (0, y), color="muted", width=0.5)
    for n in range(7):
        c.point((S0[0] + n * ELL, S0[1]), color="series2" if n else "ink", r=2.2)
    c.label(S0, "s_0", pos="above", size="footnotesize", gap=4)
    c.label((S0[0] + ELL, S0[1]), r"s_0 + \ell", pos="below", size="footnotesize", color="series2", gap=4)
    c.label((S0[0] + 6 * ELL, S0[1]), r"s_0 + 6\ell", pos="above", size="footnotesize", color="series2", gap=4)
    c.label((x0 + 0.35, y - 0.35), "s", pos="center", size="small")
    d = right
    d.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.1)
    for n, col, x in ((1, "series1", 0.36), (2, "series2", 0.52), (3, "series3", 0.66), (6, "series4", 0.82)):
        d.path([(j / 100, (j / 100) ** n) for j in range(101)], color=col, width=1.4)
        d.label((x, x**n), str(n), pos="center", size="scriptsize", color=col, halo=True)
