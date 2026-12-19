"""N1, Chapter 12, fig:tech-gamma. The gamma function through the factorials.

Gamma on (0, 4.2], cut at height 7, with the points (n, (n - 1)!) for n = 1, ..., 4, the point (1/2, sqrt(pi)) and
the minimum near x = 1.4616. The program checks the factorials, the value at 1/2 and the minimum with math.gamma,
and checks Gamma(2) with a midpoint sum of the integral.
"""

import math

from mhb.figlib import WIDE, figure, style

for n in range(1, 6):
    assert abs(math.gamma(n) - math.factorial(n - 1)) < 1e-9
assert abs(math.gamma(0.5) - math.sqrt(math.pi)) < 1e-12
xs = [1 + i / 100000 for i in range(100001)]
xm = min(xs, key=math.gamma)
assert abs(xm - 1.4616) < 1e-4 and abs(math.gamma(xm) - 0.8856) < 1e-4
m = 200000
w = 40 / m
assert abs(sum((k + 0.5) * w * math.exp(-(k + 0.5) * w) for k in range(m)) * w - 1) < 1e-6
YM = 7.0


@figure("n1-gamma", size=(WIDE, 2.2), aspect="auto", alt="The graph of the gamma function for x from 0 to 4.2. It falls steeply from high values near 0, has a low point of about 0.886 near x = 1.46, and then rises through the dots (1, 1), (2, 1), (3, 2) and (4, 6).")
def gamma(c):
    c.axes(0, 4.4, 0, YM, xlabel="x", ylabel="y", xticks=[0.5, 1, 2, 3, 4], xticklabels=[r"$\tfrac12$", r"$1$", r"$2$", r"$3$", r"$4$"], yticks=[1, 2, 6])
    c.function(math.gamma, 1 / 7.6, 4.3, n=400, ymax=YM)
    for n in range(1, 5):
        c.point((n, math.factorial(n - 1)))
    c.point((0.5, math.sqrt(math.pi)), r=1.4, color="muted")
    c.segment((xm, 0), (xm, math.gamma(xm)), color="muted", width=style.CONSTR, dash="dotted")
    c.label((0.5, math.sqrt(math.pi)), r"\sqrt\pi", pos="right", size="footnotesize")
    c.label((3, 2), r"(3, 2!)", pos="above left", size="footnotesize")
    c.label((4, 6), r"(4, 3!)", pos="left", size="footnotesize")
    c.label((3.6, math.gamma(3.6)), r"y = \Gamma(x)", pos="right", size="footnotesize")
