"""A11, Chapter 1, fig:agsc-hopf. The three maps of O(G_m) = k[x, 1/x] and the group laws they encode.

The program evaluates the three maps at points of G_m(R) for R = the real numbers. A point t is the map x -> t, and
a pair (s, t) is the map x (x) 1 -> s, 1 (x) x -> t. It checks that Delta(x) = x (x) x gives st, that eps(x) = 1 gives
the neutral element, and that S(x) = 1/x gives 1/t; then it checks the antipode axiom m (S (x) id) Delta = eta eps
on x^n for n from -3 to 3.
"""

import math

from mhb.figlib import FULL, figure

PTS = (0.5, 1.5, -2.0, 3.25, -0.75)


def delta(n):
    """Delta(x^n) = x^n (x) x^n, as the pair of exponents."""
    return (n, n)


for s in PTS:
    for t in PTS:
        a, b = delta(1)
        assert math.isclose(s ** a * t ** b, s * t)
    assert math.isclose(t ** (-1) * t, 1.0)
    for n in range(-3, 4):
        a, b = delta(n)
        assert math.isclose(t ** (-a) * t ** b, 1.0)   # m (S (x) id) Delta (x^n) = x^{-n} x^n = 1 = eps(x^n)

ALT = ("A table of three rows with two columns of boxes. The left column is headed by the Hopf algebra k[x, x inverse] "
       "and the right column by the group G_m(R), the units of R. Row one: Delta of x is x tensor x, and it encodes "
       "the product (s, t) to st. Row two: epsilon of x is 1, and it encodes the neutral element 1. Row three: S of x "
       "is x inverse, and it encodes the inverse t to t inverse. An arrow goes from each left box to its right box.")

ROWS = [(r"\Delta(x) = x \otimes x", r"(s, t) \mapsto st"),
        (r"\varepsilon(x) = 1", r"e = 1"),
        (r"S(x) = x^{-1}", r"t \mapsto t^{-1}")]
W, H = 1.8, 0.42          # the size of a box
XL, XR = 0.0, 3.0         # the centres of the two columns


@figure("a11-agsc-hopf", size=(FULL * 0.95, 2.2), alt=ALT)
def hopf(c):
    c.text((XL, 2.25), r"Hopf algebra $k[x, x^{-1}]$")
    c.text((XR, 2.25), r"group $\mathbb{G}_m(R) = R^{\times}$")
    for i, (left, right) in enumerate(ROWS):
        y = 1.6 - 0.75 * i
        c.rounded_rect(XL - W / 2, y - H / 2, XL + W / 2, y + H / 2, 0.08, color="muted", width=0.5)
        c.rounded_rect(XR - W / 2, y - H / 2, XR + W / 2, y + H / 2, 0.08, color="accent", width=0.7)
        c.label((XL, y), left, pos="center")
        c.label((XR, y), right, pos="center")
        c.arrow((XL + W / 2 + 0.08, y), (XR - W / 2 - 0.08, y), width=0.6)
