"""N9, Chapter 4, fig:pgn-kernel. The Poisson kernel of the unit ball in R^3 on the sphere, times 4 pi.

It is (1 - s^2)/(1 + s^2 - 2 s cos t)^(3/2), where s = |x| and t is the angle between x and y. The program asserts
that the total mass is 1, which is half of the integral of this function times sin t from 0 to pi.
"""

import math

from mhb.figlib import WIDE, figure

PI = math.pi


def kernel(s, t):
    return (1 - s * s) / (1 + s * s - 2 * s * math.cos(t)) ** 1.5


SIZES = (0.2, 0.5, 0.8)
for s in SIZES:
    n = 4000
    mass = sum(kernel(s, PI * (i + 0.5) / n) * math.sin(PI * (i + 0.5) / n) for i in range(n)) * PI / n / 2
    assert abs(mass - 1) < 1e-5
assert abs(kernel(0.5, 0) - 6) < 1e-12 and abs(kernel(0.5, PI) - 2 / 9) < 1e-12
assert abs(kernel(0.8, 0) - 45) < 1e-9

ALT = ("Three falling graphs over the angle from 0 to pi with a logarithmic vertical scale. For 0.2 the graph is almost "
       "flat near 1. For 0.5 it falls from 6 to 2/9. For 0.8 it falls steeply from 45 to about 0.06.")


@figure("n9-pgn-kernel", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, PI, -1.35, 1.8, xlabel="", ylabel="", xticks=[PI / 2, PI], xticklabels=[r"\frac{\pi}{2}", r"\pi"],
           yticks=[-1, 0, 1], yticklabels=["0.1", "1", "10"], origin=(0, -1.35), over=0.1, zero="0")
    c.helper((0, 0), (PI, 0))
    for s, col, dash in zip(SIZES, ("series1", "series2", "series3"), ("dotted", "dashed", "solid")):
        c.function(lambda t, s=s: math.log10(kernel(s, t)), 0, PI, n=300, color=col, dash=dash)
    c.label((2.75, math.log10(kernel(0.2, 2.75))), "|x| = 0.2", pos="above", size="footnotesize", color="series1", gap=15)
    c.label((0.75, math.log10(kernel(0.5, 0.75))), "|x| = 0.5", pos="above right", size="footnotesize", color="series2", gap=5)
    c.label((0.13, math.log10(kernel(0.8, 0.13))), "|x| = 0.8", pos="right", size="footnotesize", color="series3", gap=8)
