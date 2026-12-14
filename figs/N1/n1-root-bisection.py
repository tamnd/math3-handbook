"""N1, Chapter 1, fig:reals-root-bisection. Two ways to the square root of 2.

(a) The parabola y = t^2 on [0, 2] and the line y = 2; the set A = {t > 0 : t^2 < 2} is the part of the t-axis
under the crossing, and its supremum is sqrt 2. (b) The first seven intervals of bisection on [1, 2], one row each,
from the top down, and a dashed line at sqrt 2. The method: the program runs bisection with exact fractions, checks
the invariant a^2 < 2 <= b^2 and the halving of the length at each step.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

STEPS = []
a, b = Fraction(1), Fraction(2)
for _ in range(7):
    STEPS.append((a, b))
    m = (a + b) / 2
    a, b = (m, b) if m * m < 2 else (a, m)
for k, (a, b) in enumerate(STEPS):
    assert a * a < 2 <= b * b and b - a == Fraction(1, 2 ** k)
R2 = math.sqrt(2)

ALT = ("Two panels. On the left, the parabola y = t squared rises from the origin, a dashed horizontal line marks "
       "y = 2, and the part of the t-axis from 0 to the square root of 2 is drawn thick; the crossing point is "
       "marked. On the right, seven horizontal segments one below the other, each half as long as the one above, "
       "all containing a dashed vertical line at the square root of 2, about 1.414.")


@figure("n1-root-bisection", size=(FULL, 2.2), panels=2, ratios=(1, 1.25), aspect="auto", share=False, alt=ALT)
def root_bisection(p, q):
    p.axes(0, 2.1, 0, 4.3, xlabel="t", ylabel="y", xticks=[1, 2], yticks=[1, 2, 3, 4])
    p.function(lambda t: t * t, 0, 2.07, color="ink", width=style.CURVE)
    p.segment((0, 2), (2.1, 2), color="muted", width=style.CTRL, dash="dashed")
    p.path([(0, 0), (R2, 0)], color="accent", width=style.CURVE * 1.8)
    p.helper((R2, 0), (R2, 2))
    p.point((R2, 2), r=1.8)
    p.point((R2, 0), color="accent", hollow=True, r=2.2)
    p.label((R2, 0), r"\sqrt{2}", pos="above right", color="accent", gap=2)
    p.label((0.55, 0), "A", pos="below", color="accent", gap=3)
    p.caption = r"$\sup A = \sqrt{2}$"
    q.view(0.9, 2.1, -7.2, 0.9)
    q.segment((R2, 0.7), (R2, -6.6), color="accent", width=style.CTRL, dash="dashed")
    for k, (a, b) in enumerate(STEPS):
        q.path([(float(a), -k), (float(b), -k)], color="ink", width=style.CURVE)
        q.tick((float(a), -k), (0, 1), length=4.0)
        q.tick((float(b), -k), (0, 1), length=4.0)
        q.label((0.95, -k), str(k), pos="left", size="footnotesize")
    for t in (1, 1.5, 2):
        q.label((t, 0), f"{t:g}", pos="above", size="footnotesize", gap=3)
    q.label((R2, -6.6), r"\sqrt{2}", pos="below", color="accent", gap=2)
    q.caption = "bisection steps"
