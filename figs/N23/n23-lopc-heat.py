"""N23, Chapter 10, fig:lopc-heat. The temperature erfc(x/(2 sqrt t)) in a half-line at four times."""

import math

from mhb.figlib import FULL, figure

TIMES = ((0.1, "series1"), (0.5, "series2"), (2, "series3"), (8, "series4"))


def u(x, t):
    return math.erfc(x / (2 * math.sqrt(t)))


LEVEL = math.erfc(0.5)
Z = 1.04  # the labels stand where u = erfc(1.04), about 0.14
for _t, _c in TIMES:
    assert abs(u(math.sqrt(_t), _t) - LEVEL) < 1e-15
    assert abs((u(1e-6, _t) - 1) / 1e-6 + 1 / math.sqrt(math.pi * _t)) < 1e-4

ALT = ("Four falling curves that start together at the height 1 at x = 0. The one for the time 0.1 is nearly 0 at x = 1, "
       "and the one for the time 8 is still above 0 at x = 6. A dashed horizontal line near the height 0.48 meets each "
       "curve in a dot. The dots move to the right as the time grows.")


@figure("n23-lopc-heat", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def heat(c):
    c.axes(0, 6, 0, 1.05, xlabel="x", ylabel="u", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.12)
    c.segment((0, LEVEL), (math.sqrt(8), LEVEL), color="muted", width=0.6, dash="dashed")
    for t, col in TIMES:
        c.path([(6 * j / 400, u(6 * j / 400, t)) for j in range(401)], color=col, width=1.4)
        x = math.sqrt(t)
        c.point((x, LEVEL), color=col, r=2.2)
        z = 2 * x * Z
        c.label((z, u(z, t)), f"t = {t}", pos="above right", size="footnotesize", color=col, gap=3)
