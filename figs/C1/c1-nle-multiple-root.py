"""C1, Chapter 2, fig:nle-multiple-root. Newton's method at the triple root 1 of p(x) = (x - 1)^3 (x + 2).

p is stored as x^4 - x^3 - 3x^2 + 5x - 2 and evaluated with p' by Horner's method, as the Go function HornerDeriv
of examples/C1/roots does, from x0 = 2. Plain Newton steps shrink the error by 2/3; the modified step x - 3p/p'
converges fast. The program checks the numbers of the text: the ratio e20/e19 = 0.6667, the errors 2.0e-2 at n = 10
and 5.9e-6 at n = 30, the stop at 4.4e-6 from n = 31 where p(x) computes to 0, and the modified errors 7.7e-2,
6.4e-4, 4.5e-8, after which p(x) computes to 0. The dashed line is (4u)^(1/3) = 7.6e-6, where 3|x - 1|^3 equals
12u, the size of the rounding errors of p(x) from the sum 12 of the |a_i|. Errors of 0 are drawn at the bottom.
"""

import math

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

A = [-2.0, 5.0, -3.0, -1.0, 1.0]
U = 2.0 ** -53


def horner(x):
    p, dp = A[-1], 0.0
    for a in reversed(A[:-1]):
        dp = dp * x + p
        p = p * x + a
    return p, dp


def run(m, n):
    xs = [2.0]
    for _ in range(n):
        p, dp = horner(xs[-1])
        xs.append(xs[-1] - m * p / dp if dp != 0 else xs[-1])
    return xs


PL, MO = run(1, 40), run(3, 5)
assert round((PL[20] - 1) / (PL[19] - 1), 4) == 0.6667
assert f"{PL[10] - 1:.1e}" == "2.0e-02" and f"{PL[30] - 1:.1e}" == "5.9e-06"
assert f"{PL[31] - 1:.1e}" == "4.4e-06" and horner(PL[31])[0] == 0 and PL[40] == PL[31]
assert [f"{x - 1:.1e}" for x in MO[1:4]] == ["7.7e-02", "6.4e-04", "4.5e-08"] and horner(MO[3])[0] == 0
FLOOR = (4 * U) ** (1 / 3)
assert f"{FLOOR:.1e}" == "7.6e-06"

ALT = ("A plot of the error |x_n - 1| against n from 0 to 40 on a scale of powers of ten. Plain Newton steps (dots) "
       "fall along a straight line by a factor 2/3 per step to about 10^-5 near n = 30, then stay at 4.4 times "
       "10^-6, just below a dashed line at 7.6 times 10^-6. The modified steps (accent) drop to 5 times 10^-8 "
       "in three steps and stay there.")


@figure("c1-nle-multiple-root", size=(FULL, 2.2), aspect="auto", alt=ALT)
def multiple(c):
    logaxes(c, 0, 40.5, -9, 0.5, xlabel="n", ylabel=r"\lvert x_n - 1 \rvert", xticks=[0, 10, 20, 30, 40],
            xlog=False, yticks=[-8, -6, -4, -2, 0], over=0.6)
    c.segment((0, math.log10(FLOOR)), (40, math.log10(FLOOR)), color="muted", width=style.CONSTR, dash="dashed")
    for n, x in enumerate(PL):
        c.point((n, math.log10(max(abs(x - 1), 1e-9))), r=1.2)
    c.polyline([(n, math.log10(abs(x - 1))) for n, x in enumerate(MO)], color="accent", width=style.CURVE)
    c.label((12, math.log10(abs(PL[12] - 1))), r"\text{Newton}", pos="above right", size="footnotesize")
    c.label((3, math.log10(abs(MO[3] - 1))), r"x - 3p/p'", pos="below right", size="footnotesize", color="accent")
