"""C1, Chapter 1, fig:flp-quadratic. The small root of x^2 + bx + 1 by two formulas, as b grows.

For 60 values of b from 10 to 10^9 the program computes the root of smaller size, near -1/b, by the school formula
(-b + sqrt(b^2 - 4))/2 and by the stable pair q = -(b + sqrt(b^2 - 4))/2, x = 1/q, both in double precision. The exact
root comes from Decimal with 60 digits. It checks that the stable formula has a relative error below 2u for every b,
that the school formula has an error above 10^-9 for b = 10^4 and loses every digit at b = 10^8, and that its error
grows about like b^2 u (the dashed line). Errors below 10^-17 are drawn at 10^-17.
"""

import math
from decimal import Decimal, getcontext

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

getcontext().prec = 60
U = 2.0 ** -53
BS = [10 ** (1 + 8 * k / 59) for k in range(60)] + [1e4, 1e8]


def exact(b):
    d = (Decimal(b) ** 2 - 4).sqrt()
    return -2 / (Decimal(b) + d)          # the same number as (-b + d)/2, without cancellation


ERR = {}
for b in BS:
    d = math.sqrt(b * b - 4)
    naive = (-b + d) / 2
    stable = 1 / (-(b + d) / 2)
    ex = exact(b)
    ERR[b] = tuple(float(abs((Decimal(v) - ex) / ex)) for v in (naive, stable))
    assert ERR[b][1] < 2 * U
assert ERR[1e4][0] > 1e-9 and ERR[1e8][0] > 0.2
FLOOR = -17

ALT = ("A plot of the relative error of the small root against b from 10 to 10^9, both on scales of powers of ten. "
       "The school formula (dots) climbs from about 5 times 10^-15 at b = 10 to 1 near b = 10^8, close to a dashed "
       "line of slope 2. The stable formula (accent) stays at the bottom of the plot, near or below 10^-16, for "
       "every b.")


@figure("c1-flp-quadratic", size=(FULL, 2.2), aspect="auto", alt=ALT)
def quadratic(c):
    logaxes(c, 1, 9.1, -17, 0.4, xlabel="b", ylabel="", xticks=range(1, 10), yticks=[-16, -12, -8, -4, 0], over=0.15)
    c.segment((1, math.log10(100 * U)), (8.2, math.log10(10 ** 16.4 * U)), color="muted", width=style.CONSTR,
              dash="dashed")
    pts = sorted((math.log10(b), math.log10(max(e[0], 10.0 ** FLOOR))) for b, e in ERR.items())
    for p in pts:
        c.point(p, r=1.1, color="ink")
    c.polyline(sorted((math.log10(b), math.log10(max(e[1], 10.0 ** FLOOR))) for b, e in ERR.items()),
               color="accent", width=style.CURVE)
    c.label((5.0, -1.5), r"\text{school formula}", pos="left", size="footnotesize")
    c.label((5.0, -16.2), r"\text{stable formula}", pos="above", size="footnotesize", color="accent",
            halo=True)
