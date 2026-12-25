"""N1, Chapter 5, fig:cont-epsilon-delta. The boxes of the definition of a limit around a point of a graph.

The graph of f(x) = x^2 near a = 1, with L = 1. For each epsilon the horizontal band |y - L| < epsilon is shaded, and
delta is the largest number such that the graph over (1 - delta, 1 + delta) stays in the band: delta = min(1 -
sqrt(1 - epsilon), sqrt(1 + epsilon) - 1). (a) epsilon = 0.5, delta = 0.22. (b) epsilon = 0.2, delta = 0.095. The
program checks on a fine grid that the graph over the delta interval lies in the band, and that a slightly larger
delta fails.
"""

import math

from mhb.figlib import FULL, figure, style

A, L = 1.0, 1.0


def f(x):
    return x * x


def delta(eps):
    return min(1 - math.sqrt(1 - eps), math.sqrt(1 + eps) - 1)


for eps in (0.5, 0.2):
    d = delta(eps)
    xs = [A - d + 2 * d * i / 1000 for i in range(1, 1000)]
    assert all(abs(f(x) - L) < eps for x in xs)
    assert abs(f(A + 1.05 * d) - L) > eps
assert abs(delta(0.5) - 0.2247) < 1e-3 and abs(delta(0.2) - 0.0954) < 1e-3


def panel(c, eps):
    d = delta(eps)
    c.axes(0, 1.7, 0, 2.3, xlabel="x", ylabel="y", xticks=[A - d, A, A + d],
           xticklabels=["", r"$a$", ""], yticks=[L - eps, L, L + eps],
           yticklabels=[r"$L-\varepsilon$", r"$L$", r"$L+\varepsilon$"])
    c.region([(0, L - eps), (1.7, L - eps), (1.7, L + eps), (0, L + eps)], color="accent", k=0.88)
    c.region([(A - d, 0), (A + d, 0), (A + d, 2.3), (A - d, 2.3)], color="ink", k=0.9)
    c.polygon([(A - d, L - eps), (A + d, L - eps), (A + d, L + eps), (A - d, L + eps)], color="ink", width=style.CTRL)
    c.function(f, 0.05, 1.5, color="accent")
    c.segment((A, 0), (A, L), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, L), (A, L), color="muted", width=style.CONSTR, dash="dashed")
    c.point((A, L), r=1.5)
    c.brace((A - d, 2.3), (A + d, 2.3), r"2\delta", size="footnotesize")


@figure("n1-epsilon-delta", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt="Two copies of a rising curve with a horizontal band of height two epsilon and a vertical band of width two delta; the curve passes through the box where they cross. On the left epsilon is 0.5 and delta is about 0.22. On the right epsilon is 0.2 and delta about 0.095, so both bands are thinner.")
def epsilon_delta(a, b):
    panel(a, 0.5)
    a.caption = r"$\varepsilon = 0.5$, $\delta \approx 0.22$"
    panel(b, 0.2)
    b.caption = r"$\varepsilon = 0.2$, $\delta \approx 0.095$"
