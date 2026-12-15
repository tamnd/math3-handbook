"""N1, Chapter 10, fig:ri-continuous-integrable. Uniform continuity makes each box of a fine partition thin.

The function f(x) = 1 + 0.8 x - 0.35 x^2 + 0.04 x^3 on [0, 4] has |f'(x)| <= 0.8, so two points closer than 0.5 have
values closer than 0.4. With eight equal pieces of width 0.5, each box [x_{k-1}, x_k] x [m_k, M_k] that holds the
graph over its piece has a height M_k - m_k < epsilon = 0.5. The bar on the right shows epsilon. Then U - L < epsilon
(b - a). The program computes the boxes from the ends and the critical point near 1.56 and checks the heights.
"""

import math

from mhb.figlib import WIDE, figure, style


def f(x):
    return 1 + 0.8 * x - 0.35 * x * x + 0.04 * x ** 3


CRIT = (0.7 - math.sqrt(0.49 - 0.384)) / 0.24
assert abs(CRIT - 1.5601) < 1e-3
N, EPS = 8, 0.5
XS = [4 * k / N for k in range(N + 1)]


def box(lo, hi):
    vals = [f(lo), f(hi)] + ([f(CRIT)] if lo < CRIT < hi else [])
    return min(vals), max(vals)


BOX = [box(XS[k - 1], XS[k]) for k in range(1, N + 1)]
assert max(s - m for m, s in BOX) < 0.4 < EPS
for k in range(1, N + 1):
    grid = [f(XS[k - 1] + 0.5 * i / 200) for i in range(201)]
    assert abs(min(grid) - BOX[k - 1][0]) < 1e-5 and abs(max(grid) - BOX[k - 1][1]) < 1e-5


@figure("n1-continuous-integrable", size=(WIDE, 2.1), aspect="auto", alt="A gently curving graph over eight equal strips; over each strip a thin box holds the graph. A bar at the right shows the height epsilon, which is larger than each box.")
def continuous_integrable(c):
    c.axes(0, 4.5, 0.7, 1.75, origin=(0, 0.7), xlabel="x", ylabel="y", xticks=[0, 0.5, 4], xticklabels=[r"$a$", r"$a + \delta$", r"$b$"], yticks=[1])
    for k in range(1, N + 1):
        m, s = BOX[k - 1]
        c.region([(XS[k - 1], m), (XS[k], m), (XS[k], s), (XS[k - 1], s)], k=0.7, edge="ink", width=style.CONSTR)
        c.segment((XS[k - 1], 0.7), (XS[k - 1], m), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((4, 0.7), (4, BOX[-1][0]), color="muted", width=style.CONSTR, dash="dotted")
    c.function(f, 0, 4.05)
    c.region([(4.25, 1.05), (4.38, 1.05), (4.38, 1.05 + EPS), (4.25, 1.05 + EPS)], color="grey", k=0.4)
    c.label((4.38, 1.05 + EPS / 2), r"\varepsilon", pos="right", size="footnotesize")
