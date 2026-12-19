"""N1, Chapter 6, fig:int-fixed-point. Continuous maps of [0, 1] into itself meet the diagonal.

(a) f(x) = 0.9 - 0.8 x + 0.3 x^2 starts above the diagonal y = x and ends below it, so it crosses it; the crossing is
the fixed point p = (1.8 - sqrt(2.16)) / 0.6 = 0.5505. (b) f(x) = x - 3 (x - 0.2)(x - 0.5)(x - 0.85) crosses the
diagonal three times, at 0.2, 0.5 and 0.85. In both panels the graph stays in the unit square. The program checks
that the graphs stay in the square, and checks the fixed points.
"""

import math

from mhb.figlib import FULL, figure, style


def f1(x):
    return 0.9 - 0.8 * x + 0.3 * x * x


def f2(x):
    return x - 3 * (x - 0.2) * (x - 0.5) * (x - 0.85)


P = (1.8 - math.sqrt(2.16)) / 0.6
GRID = [i / 1000 for i in range(1001)]
assert all(0 <= f1(x) <= 1 and 0 <= f2(x) <= 1 for x in GRID)
assert abs(f1(P) - P) < 1e-12 and abs(P - 0.5505) < 1e-4
assert all(abs(f2(q) - q) < 1e-12 for q in (0.2, 0.5, 0.85))


def square(c):
    c.axes(0, 1.08, 0, 1.08, xlabel="x", ylabel="y", xticks=[1], yticks=[1])
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.CONSTR)
    c.segment((0, 0), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.label((1, 1), r"y = x", pos="right", size="footnotesize")


@figure("n1-fixed-point-diagonal", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt="Two unit squares with the dashed diagonal. Left: a falling curve from the top left to the right side crosses the diagonal once. Right: a wavy curve crosses the diagonal three times.")
def fixed_point(a, b):
    square(a)
    a.function(f1, 0, 1, color="accent")
    a.point((P, P), r=1.6)
    a.label((P, P), r"(p, p)", pos="right", size="footnotesize", gap=6)
    a.caption = "one fixed point"
    square(b)
    b.function(f2, 0, 1, color="accent")
    for q in (0.2, 0.5, 0.85):
        b.point((q, q), r=1.6)
    b.caption = "three fixed points"
