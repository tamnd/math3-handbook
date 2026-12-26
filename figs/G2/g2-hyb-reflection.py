"""G2, Chapter 10, fig:hyb-reflection. The reflection that swaps two points.

In the plane x2 = 0, with x1 across and x3 up, take x and y on the upper branch at the parameters 1.2 and -0.4. The
vector n = x - y is spacelike, and the mirror is the set of vectors v with <v, n> = 0. It is the line through 0 in
the direction (n3, n1), the Euclidean mirror image of n in the line x3 = x1. The program checks that the mirror
passes through the midpoint m at the parameter 0.4, and that the reflection v -> v - 2<v, n>n/<n, n> sends x to y.
"""

import numpy as np

from mhb.figlib import figure


def form(x, y):
    return x[0] * y[0] - x[1] * y[1]


def hyp(t):
    return np.array([np.sinh(t), np.cosh(t)])


A, B = 1.2, -0.4
X, Y = hyp(A), hyp(B)
N = X - Y
assert form(N, N) > 0
MID = hyp((A + B) / 2)
MIRROR = np.array([N[1], N[0]])
assert abs(MID[0] * MIRROR[1] - MID[1] * MIRROR[0]) < 1e-12
RX = X - 2 * form(X, N) / form(N, N) * N
assert np.allclose(RX, Y, atol=1e-12)

ALT = ("Axes x1 across and x3 up, with the dashed light cone and the upper branch of the hyperbola. Two points x and "
       "y lie on the branch, x to the right and higher. An arrow goes from y to x. A line through the origin and the "
       "point m between x and y on the branch is the mirror; it is as steep as the arrow is flat: the two directions "
       "are mirror images of each other in the dashed line at 45 degrees.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("g2-hyb-reflection", size=(3.4, 2.8), alt=ALT)
def reflection(c):
    halo_axes(c, -1.6, 2.4, -0.3, 2.6, xlabel="x_1", ylabel="x_3")
    c.segment((0, 0), (2.4, 2.4), color="muted", width=0.6, dash="dashed")
    c.segment((0, 0), (-1.6, 1.6), color="muted", width=0.6, dash="dashed")
    xs = np.linspace(-1.4, 2.0, 101)
    c.curve([(x, np.sqrt(1 + x * x)) for x in xs], color="accent", width=1.2)
    end = MIRROR / MIRROR[1] * 2.5
    c.segment((0, 0), end, color="ink", width=1.0)
    c.arrow(Y, X, color="ink")
    c.label((X + Y) / 2 + np.array([-0.15, 0.05]), r"x - y", pos="above")
    c.point(X, r"x", pos="above left")
    c.point(Y, r"y", pos=100)
    c.point(MID, r"m", pos="above left")
    c.label(end, "mirror", pos="above", math=False)
