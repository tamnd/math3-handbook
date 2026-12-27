"""N24, Chapter 1, fig:volt-mittag. The solutions E_b(-t^b) for b = 1/2, 3/4 and 1.

E_b(z) is the sum of z^n/Gamma(nb + 1). For b = 1/2 the function is e^t erfc(sqrt t), and for b = 1 it is e^{-t}. The
program checks both formulas, and the values .7236, .4276 and .2554 at t = .1, 1 and 4.
"""

import math

from mhb.figlib import FULL, figure


def solution(b, t):
    if b == 1:
        return math.exp(-t)
    if b == 0.5:
        return math.exp(t) * math.erfc(math.sqrt(t))
    return series(b, t)


def series(b, t):
    if t == 0:
        return 1.0
    return math.fsum((-1) ** n * math.exp(n * b * math.log(t) - math.lgamma(n * b + 1)) for n in range(150))


for _t, _v in ((0.1, 0.7236), (1, 0.4276), (4, 0.2554)):
    assert abs(solution(0.5, _t) - _v) < 5e-5
    assert abs(series(0.5, _t) - solution(0.5, _t)) < 1e-10 and abs(series(1, _t) - math.exp(-_t)) < 1e-12

ALT = ("Three falling curves that start at the height 1 for the time 0, drawn for times from 0 to 6. The curve for one "
       "half starts with a vertical tangent, and it is the lowest at first and the highest at the end, at 0.21. The "
       "curve for 1 is the exponential function, and it ends near 0. The curve for three quarters ends at 0.09.")


@figure("n24-volt-mittag", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def mittag(c):
    c.axes(0, 6.3, 0, 1.08, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.04)
    for b, col in ((0.5, "series1"), (0.75, "series2"), (1, "series3")):
        pts = [(6 * (i / 400) ** 2, solution(b, 6 * (i / 400) ** 2)) for i in range(401)]
        c.polyline(pts, color=col, width=1.3)
    c.label((3.2, solution(0.5, 3.2)), r"\beta = \frac12", pos="above right", size="footnotesize", color="series1", gap=2)
    c.label((5.1, solution(0.75, 5.1)), r"\beta = \frac34", pos="above right", size="footnotesize", color="series2", gap=0)
    c.label((1.6, solution(1, 1.6)), r"\beta = 1", pos="below left", size="footnotesize", color="series3", gap=2)
