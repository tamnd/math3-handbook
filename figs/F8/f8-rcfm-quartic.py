"""F8 Chapter 6, fig:rcfm-quartic. The points (a, b) for which x^4 + ax + b >= 0 for all real x.

The program draws the boundary 256 b^3 = 27 a^4, b >= 0, and checks on a grid that the polynomial is nowhere negative
just above the curve and somewhere negative just below it. At (-4, 3) the polynomial is (x - 1)^2 (x^2 + 2x + 3).
"""

from mhb.figlib import FULL, figure

A = 4.0


def bmin(a):
    return (27 * a ** 4 / 256) ** (1 / 3)


def least(a, b):
    xs = [-3 + 6 * k / 6000 for k in range(6001)]
    return min(x ** 4 + a * x + b for x in xs)


for a in (-4, -2.5, -1, 0.5, 2, 3.5):
    assert least(a, bmin(a) + 1e-3) >= 0 > least(a, bmin(a) - 1e-2)
assert abs(bmin(-4) - 3) < 1e-12
# (x - 1)^2 (x^2 + 2x + 3) = x^4 - 4x + 3
assert [1 * 3, -2 * 3 + 1 * 2, 1 * 3 - 2 * 2 + 1, 1 * 2 - 2, 1] == [3, -4, 0, 0, 1]

TOP = 4.2
ALT = ("The plane with axes a and b. A shaded region lies above a curve that touches the origin and rises on both "
       "sides like the graph of the absolute value of a to the power 4/3, up to b = 3 at a = -4 and at a = 4. The "
       "curve is labelled 256 b cubed = 27 a to the fourth. A dot marks the point (-4, 3).")


@figure("f8-rcfm-quartic", size=(FULL * 0.62, 2.4), alt=ALT)
def quartic(c):
    n = 160
    curve = [(-A + 2 * A * k / n, bmin(-A + 2 * A * k / n)) for k in range(n + 1)]
    c.region(curve + [(A, TOP), (-A, TOP)])
    c.axes(-4.6, 4.6, -0.6, TOP, xlabel="a", ylabel="b", xticks=(-4, -2, 2, 4), yticks=(1, 2, 3, 4))
    c.curve(curve)
    c.point((-4, 3), label="(-4, 3)", pos="above right", r=2.0)
    c.label((2.9, bmin(2.9)), "256 b^3 = 27 a^4", pos="below right", size="footnotesize", gap=4)
