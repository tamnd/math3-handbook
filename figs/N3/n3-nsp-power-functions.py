"""N3, Chapter 7, fig:nsp-power-functions.

The powers x^n on [0, 1] for n = 1, 2, 4, 8 and 32. They tend to 0 at each x < 1 and to 1 at x = 1, so the limit
jumps at 1. The distance from x^n to the limit in B[0, 1] is sup_{x < 1} x^n = 1 for each n.

The method: the program checks that x^n > 1/2 for x close to 1, at x = 2^(-1/(2n)), for each n drawn.
"""

from mhb.figlib import FULL, figure

NS = (1, 2, 4, 8, 32)
for n in NS:
    x = 2 ** (-1 / (2 * n))
    assert x < 1 and x ** n > 0.5
COLS = ("series1", "series2", "series3", "series4", "series5")
ALT = ("Axes with x and y from 0 to 1. Five curves start at the origin and end at the point (1, 1); the higher the "
       "power, the longer the curve stays near 0 before it rises steeply near x = 1. The limit is drawn as a thick "
       "segment on the x-axis from 0 to 1 with a hollow end at 1, and a filled dot at (1, 1).")


@figure("n3-nsp-power-functions", size=(FULL * 0.55, 2.1), alt=ALT)
def powers(c):
    c.view(-0.15, 1.3, -0.18, 1.22)
    c.axes(0, 1.08, 0, 1.05, xticks=(1,), yticks=(1,), over=0.06)
    xs = [i / 400 for i in range(401)]
    for n, col in zip(NS, COLS):
        c.curve([(x, x ** n) for x in xs], color=col, width=0.9)
    c.segment((0, 0), (1, 0), color="ink", width=1.8)
    c.point((1, 0), hollow=True, r=1.8)
    c.point((1, 1), r=1.8)
    c.label((0.55, 0.55), "x", pos="above left", size="scriptsize", color="series1")
    c.label((0.93, 0.93 ** 32), "x^{32}", pos="right", size="scriptsize", color="series5")
