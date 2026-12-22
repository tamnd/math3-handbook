"""N11, Chapter 5, fig:emx-opening. The solutions of -u'' - mu u = 1 on (0, 1) with u(0) = u(1) = 0 for mu = 0, 8, 12.

The program checks the values in the middle, the equation with a second difference, and the signs.
"""

import math

from mhb.figlib import FULL, figure


def u(mu, x):
    if mu == 0:
        return x * (1 - x) / 2
    s = math.sqrt(mu)
    return (math.cos(s * (x - 0.5)) / math.cos(s / 2) - 1) / mu


for mu, middle in ((0, 0.125), (8, 0.677), (12, -0.602)):
    assert abs(u(mu, 0.5) - middle) < 5e-4 and abs(u(mu, 0)) < 1e-12 and abs(u(mu, 1)) < 1e-12
    for i in range(1, 100):
        x, h = i / 100, 1e-3
        assert u(mu, x) * middle > 0
        assert abs(-(u(mu, x + h) - 2 * u(mu, x) + u(mu, x - h)) / h ** 2 - mu * u(mu, x) - 1) < 1e-4

ALT = ("Two panels with graphs over the interval from 0 to 1, all 0 at both ends. (a) A low arch with the height 0.125"
       " for mu = 0 and a high arch with the height 0.677 for mu = 8. (b) For mu = 12 the graph hangs below the axis"
       " and reaches -0.602 in the middle.")


@figure("n11-emx-opening", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    xs = [i / 120 for i in range(121)]
    one.axes(0, 1, 0, 0.75, xlabel="x", ylabel="u", xticks=[0, 0.5, 1], yticks=[0, 0.25, 0.5, 0.75], over=0.05)
    one.path([(x, u(8, x)) for x in xs], color="accent", width=1.5)
    one.path([(x, u(0, x)) for x in xs], color="ink", width=1.3)
    one.label((0.5, 0.677), r"\mu = 8", pos="above", size="footnotesize", gap=3)
    one.label((0.5, 0.125), r"\mu = 0", pos="above", size="footnotesize", gap=3)
    two.axes(0, 1, -0.7, 0.1, xlabel="", ylabel="u", xticks=[0.5, 1], yticks=[-0.6, -0.4, -0.2], over=0.05)
    two.label((1.05, 0), "x", pos="right", gap=2)
    two.path([(x, u(12, x)) for x in xs], color="accent", width=1.5)
    two.label((0.5, -0.602), r"\mu = 12", pos="above", size="footnotesize", gap=5)
