"""N13, Chapter 10, fig:hos-airy. The Airy function on [-15, 3] and its main term of eq:hos-airy-main for x <= -0.4.

Ai comes from its power series with 60 decimal digits. The program checks the values at -5 and -2 and the main terms of ex:hos-airy.
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure

getcontext().prec = 60
AI0 = Decimal("0.355028053887817239260063186004183176397979174199178")
AI1 = Decimal("-0.258819403792806798405183560189203963479091138354934")


def airy(x):
    x = Decimal(repr(x))
    cube = x ** 3
    f, g = Decimal(1), x
    sf, sg = f, g
    k = 0
    while k < 5 or abs(f) + abs(g) > Decimal("1e-40"):
        k += 3
        f = f * cube / (k * (k - 1))
        g = g * cube / (k * (k + 1))
        sf += f
        sg += g
    return float(AI0 * sf + AI1 * sg)


def main_term(x):
    r = -x
    return math.pi ** -0.5 * r ** -0.25 * math.cos(2 / 3 * r ** 1.5 - math.pi / 4)


assert f"{airy(-5):.5f}" == "0.35076" and f"{main_term(-5):.5f}" == "0.34968" and f"{airy(-5) - main_term(-5):.4f}" == "0.0011"
assert f"{airy(-2):.5f}" == "0.22741" and f"{main_term(-2):.5f}" == "0.21510"
assert all(abs(airy(-r) - main_term(-r)) <= 0.1 * r ** -1.75 for r in range(1, 16))

ALT = ("Two curves over x from -15 to 3. The solid curve oscillates for negative x with waves that become longer toward 0, and falls "
       "to 0 for positive x. The dashed curve covers it for x below -2 and leaves it near x = 0.")


@figure("n13-hos-airy", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def picture(c):
    c.axes(-15, 3.5, -0.5, 0.65, xlabel="x", ylabel="", xticks=[-15, -10, -5], yticks=[-0.4, 0.4], yticklabels=["-0.4", "0.4"],
           zero="", halo=("x-10", "x-5", "y0.4"), over=0.12)
    c.curve([(-15 + i * 0.03, airy(round(-15 + i * 0.03, 2))) for i in range(601)], color="accent", width=1.4)
    c.path([(-15 + i * 0.02, main_term(-15 + i * 0.02)) for i in range(731)], color="ink", width=0.8, dash="dashed")
    c.label((1.1, airy(1.1)), r"\operatorname{Ai}", pos="above right", color="accent")
