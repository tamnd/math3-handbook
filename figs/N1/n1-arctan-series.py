"""N1, Chapter 15, fig:ps-arctan. The partial sums of the series of A(x) = arctan x.

The partial sums x - x^3/3 + ... of degree 1, 3, 9 and 21 (series colours) and A(x) = arctan x (black) on
[-1.5, 1.5]. At x = 1/5 (the point) all of them agree with A to the eye. At x = 1 (dashed) they approach pi/4
slowly, and for |x| > 1 they swing away from the function. The function arctan comes from Chapter 16 and is used
only to draw. The method: the program checks the alternating bound at x = 1/5 and at x = 1, and the swing at 1.3.
"""

import math

from mhb.figlib import FULL, figure, style

DEGS = (1, 3, 9, 21)


def s(d, x):
    return sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(d // 2 + 1))


for d in DEGS:
    assert abs(s(d, 0.2) - math.atan(0.2)) <= 0.2 ** (d + 2) / (d + 2)
    assert abs(s(d, 1) - math.pi / 4) <= 1 / (d + 2)
assert abs(s(21, 1.3) - math.atan(1.3)) > 3

ALT = ("One panel. The black graph of arctan x rises gently through the origin. Four polynomial curves agree with it "
       "near 0, where a point marks x = 1/5; between the dashed vertical lines at -1 and 1 they stay close to it, "
       "and outside these lines the curves of degree 9 and 21 turn away sharply, up on the right and down on the "
       "left. The line of degree 1 and the curve of degree 3 leave it more slowly.")


@figure("n1-arctan-series", size=(FULL, 2.2), aspect="auto", alt=ALT)
def arctan(c):
    c.view(-1.65, 1.65, -1.6, 1.6)
    c.axes(-1.5, 1.5, -1.5, 1.5, xticks=[-1, -0.5, 0.5, 1], yticks=[-1, 1])
    for x0 in (-1, 1):
        for y0, y1 in ((-1.5, -0.32), (0.12, 1.5)):
            c.segment((x0, y0), (x0, y1), color="muted", width=style.CTRL, dash="dashed")
    for i, d in enumerate(DEGS):
        c.function(lambda x, d=d: s(d, x), -1.5, 1.5, ymax=1.7, color=f"series{i + 1}", width=style.VECTOR,
                   dash=style.SERIES_DASH[i])
    c.function(math.atan, -1.5, 1.5, color="ink", width=style.CURVE)
    c.point((0.2, math.atan(0.2)), r=1.8)
    c.label((1.5, math.atan(1.5)), "A", pos="right", size="footnotesize", gap=2)
    c.label((1.5, s(3, 1.5)), "3", pos="right", color="series2", size="footnotesize", gap=2)
    c.label((1.3, 1.55), "9", pos="right", color="series3", size="footnotesize", gap=2)
    c.label((1.15, 1.55), "21", pos="left", color="series4", size="footnotesize", gap=2)
    c.label((1.5, s(1, 1.5)), "1", pos="right", color="series1", size="footnotesize", gap=2)
