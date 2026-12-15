"""N1, Chapter 13, fig:num-float-difference. Truncation and rounding in a difference quotient.

The program computes q(h) = ((1 + h)^3 - 1)/h in float64 for h = 10^(-k/4), k = 0 to 60, and plots log10 of the
error |q(h) - 3| against log10 h. The exact quotient is 3 + 3h + h^2, so for large h the error is the truncation
3h + h^2. For small h the rounding of (1 + h)^3 to float64 makes an error of about u = 2^-53 in a number near 1,
and the division by h turns it into an error of about u/h. The two grey lines are 3h and 2u/h. The program checks
that the smallest error is near h = 1e-8, the square root of u, and the values the text quotes.
"""

import math

from mhb.figlib import FULL, figure, style

U = 2.0 ** -53


def q(h):
    return ((1 + h) ** 3 - 1) / h


PTS = []
for k in range(0, 61):
    h = 10.0 ** (-k / 4)
    e = abs(q(h) - 3)
    PTS.append((math.log10(h), math.log10(e) if e > 0 else -12))
best = min(PTS, key=lambda t: t[1])
assert -8.6 <= best[0] <= -7.4 and best[1] < -8
assert abs(q(1e-1) - 3 - 0.31) < 1e-9
assert 2e-4 < abs(q(1e-12) - 3) < 4e-4 and 0.2 < abs(q(1e-15) - 3) < 0.4

ALT = ("A plot of the error of a difference quotient against the step h, both on a scale of powers of ten. The "
       "points fall along a straight line as h decreases from 1 to about 10 to the minus 8, then rise again, "
       "scattered, along a second line as h decreases further to 10 to the minus 15. The plot has the shape of a V.")


@figure("n1-float-difference", size=(FULL, 2.4), aspect="auto", alt=ALT)
def float_difference(a):
    a.axes(-15.5, 0.3, -10, 1.2, xlabel="\\log_{10} h", ylabel="", origin=(-15.5, -10), zero="",
           xticks=[-15, -12, -9, -6, -3, 0], yticks=[-10, -8, -6, -4, -2, 0])
    a.segment((-9.2, math.log10(3) - 9.2), (0, math.log10(3)), color="muted", width=style.CONSTR, dash="dashed")
    lo = math.log10(2 * U)
    a.segment((-15.5, lo + 15.5), (-6.6, lo + 6.6), color="muted", width=style.CONSTR, dash="dashed")
    a.label((-1.5, math.log10(3) - 1.5), "3h", pos="below right", color="muted", size="footnotesize")
    a.label((-6.6, lo + 6.6), "2u/h", pos="right", color="muted", size="footnotesize", gap=4)
    a.polyline(PTS, color="accent", width=style.VECTOR)
    for p in PTS:
        a.point(p, color="accent", r=1.0)
    a.point(best, color="ink", hollow=True, r=2.2)
    a.label((-15.5, 1.2), "\\log_{10} \\text{error}", pos="right", size="footnotesize", gap=4)
