"""A5, Chapter 5, fig:ffld-cyclic. The fifteen powers of a generator of F_16^x around a circle.

F_16 = F_2[x]/(x^4 + x + 1) and alpha is the class of x. The point k on the circle is alpha^k, for k = 0, ..., 14,
labelled outside by its coefficients c_0 c_1 c_2 c_3 (alpha^k = c_0 + c_1 alpha + c_2 alpha^2 + c_3 alpha^3).
alpha^15 = 1 and no smaller power is 1, so alpha generates F_16^x. The triangle joins 1, alpha^5 and alpha^10, the
subgroup of order 3, which is F_4^x: alpha^5 = alpha + alpha^2 is a root of x^2 + x + 1. The program checks
the powers, the order 15 and that alpha^5 and alpha^10 are the roots of x^2 + x + 1.
"""

import math

from mhb.figlib import figure

F = 0b10011  # x^4 + x + 1


def mul(a, b, f=F, n=4):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> n & 1:
            a ^= f
    return r


POW = [1]
for _ in range(15):
    POW.append(mul(POW[-1], 0b10))
assert POW[15] == 1 and 1 not in POW[1:15]
assert sorted(POW[:15]) == list(range(1, 16))
assert POW[4] == 0b0011 and POW[5] == 0b0110  # alpha^4 = 1 + alpha, alpha^5 = alpha + alpha^2
for k in (5, 10):
    a = POW[k]
    assert mul(a, a) ^ a ^ 1 == 0  # a^2 + a + 1 = 0


def bits(v):
    return "".join(str(v >> i & 1) for i in range(4))  # c_0 c_1 c_2 c_3


assert bits(POW[0]) == "1000" and bits(POW[3]) == "0001" and bits(POW[4]) == "1100"

ALT = ("Fifteen dots on a circle, numbered 0 to 14 clockwise from the top: the powers alpha to the k of a generator "
       "of the multiplicative group of F 16. Outside each dot are its four coefficients, such as 1000 for 1, 0100 for "
       "alpha, 1100 for alpha to the fourth, which is 1 plus alpha. A shaded triangle joins the dots 0, 5 and 10, the "
       "subgroup of order 3, which is the multiplicative group of F 4.")


@figure("a5-ffld-cyclic", size=(3.4, 3.4), alt=ALT)
def cyclic(c):
    R = 1.0
    pts = []
    for k in range(15):
        t = math.pi / 2 - 2 * math.pi * k / 15
        pts.append((R * math.cos(t), R * math.sin(t)))
    c.circle((0, 0), R, color="muted", width=0.5)
    c.polygon([pts[0], pts[5], pts[10]], color="accent", width=1.0)
    c.region([pts[0], pts[5], pts[10]], color="accent", k=0.85)
    for k, (x, y) in enumerate(pts):
        t = math.degrees(math.atan2(y, x))
        c.point((x, y), color="accent" if k % 5 == 0 else "ink")
        c.label((0.82 * x, 0.82 * y), str(k), pos="center", size="footnotesize",
                color="accent" if k % 5 == 0 else "ink")
        c.label((x, y), bits(POW[k]), pos=t, size="footnotesize", math=False, gap=3)
    c.label((0, -0.12), r"\mathbb{F}_4^\times", pos="center", color="accent")
