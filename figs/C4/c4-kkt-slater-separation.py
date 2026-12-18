"""C4, Chapter 3, fig:kkt-slater-separation. The set G of the proof of Slater's theorem for one variable.

The problem is: minimize f(x) = x^2 + 1 subject to g(x) = (x - 2)(x - 4) <= 0, with p* = 5 at x* = 2. The set G
holds the pairs (u, t) with g(x) <= u and f(x) <= t for some x. Its lower left boundary is the curve
(g(x), f(x)) for 0 <= x <= 3, with a vertical ray up from (-1, 10) and a horizontal ray to the right from (8, 1).
The program checks that f + 2g - 5 = 3(x - 2)^2 >= 0, so the line t = 5 - 2u supports G at (0, 5), and checks
that each point (g(x), f(x)) with x outside [0, 3] lies above and to the right of a point of the boundary curve."""

import numpy as np

from mhb.figlib import WIDE, figure


def g(x):
    return (x - 2) * (x - 4)


def f(x):
    return x * x + 1


for x in np.linspace(-3, 7, 201):
    assert abs(f(x) + 2 * g(x) - 5 - 3 * (x - 2) ** 2) < 1e-9
    assert f(x) + 2 * g(x) >= 5 - 1e-12
    if x < 0:
        assert g(x) >= g(0) and f(x) >= f(0)
    if x > 3:
        assert g(x) >= g(3) and f(x) >= f(3)
assert g(2) == 0 and f(2) == 5 and g(3) == -1 and f(3) == 10 and g(0) == 8 and f(0) == 1
U0, U1, T0, T1 = -2.2, 9.6, -0.6, 12.4
CURVE = [(g(x), f(x)) for x in np.linspace(0, 3, 121)]
TOP = T1 - 0.8
REGION = [(-1.0, TOP)] + CURVE[::-1] + [(U1, 1.0), (U1, TOP)]

ALT = ("Axes u and t. A tinted convex set G fills the upper right part. Its lower left boundary is a curve that runs "
       "from (8, 1) up to (-1, 10), continued by a horizontal ray to the right and a vertical ray upward. A straight "
       "line of slope -2 touches the curve at the point (0, 5) on the t-axis, and the set lies above the line.")


@figure("c4-kkt-slater-separation", size=(WIDE, 3.0), alt=ALT)
def slater_separation(c):
    c.view(U0, U1 + 0.4, T0, T1)
    c.region(REGION, color="accent", k=0.8)
    c.axes(U0, U1, T0, TOP, xlabel="u", ylabel="t", xticks=[-1, 4, 8], yticks=[1, 5, 10])
    c.polyline(CURVE, color="ink", width=0.8)
    c.segment((-1.0, 10.0), (-1.0, TOP), color="ink", width=0.8)
    c.segment((8.0, 1.0), (U1, 1.0), color="ink", width=0.8)
    c.segment((-2.0, 9.0), (2.8, -0.6), color="accent", width=0.8)
    c.label((2.3, 0.4), "t = 5 - 2u", pos="right", size="footnotesize", color="accent")
    c.point((0, 5), label="(0, 5)", pos="above right")
    c.label((5.5, 8.0), "\\mathcal{G}")
