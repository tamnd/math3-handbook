"""G6, Chapter 1, fig:rsurf-klein. The real points of the Klein quartic in the chart z = 1.

The curve is x^3 y + y^3 + x = 0, the chart z = 1 of x^3 y + y^3 z + z^3 x = 0. For each x the values of y are the
real roots of the cubic y^3 + x^3 y + x, whose discriminant -x^2 (4 x^7 + 27) is negative for x > XC = -(27/4)^(1/7),
about -1.314, and positive for x < XC. So the real curve has two branches. The branch A is the graph of the largest
real root over the whole x-axis; it passes through (0, 0) with tangent x = 0 (there y is about -x^(1/3)), lies in the
second and fourth quadrants, rises like |x|^(3/2) as x -> -infinity and tends to 0 from below like -1/x^2 as
x -> +infinity. The branch B lives over x <= XC, in the third quadrant: it has a vertical tangent at (XC, -3/(2 XC^2)),
its upper arm tends to 0 from below like -1/x^2 and its lower arm falls like -|x|^(3/2) as x -> -infinity. The ends
with y -> 0 go to the point (1 : 0 : 0) at infinity, and the ends with |y| -> infinity, where x is about -|y|^(2/3),
go to (0 : 1 : 0). The arms of B are drawn with x = XC - s^2, so the fold is smooth, and A with x = s^3 near 0. The
program checks the discriminant, the number of real roots on each side of XC, the two branches and the four
asymptotic laws, and that the curve meets the axes only at (0, 0).
"""

import math

import numpy as np

from mhb.figlib import HALF, figure

XC = -(27 / 4) ** (1 / 7)
BOX = 2.6          # the window |x|, |y| <= BOX


def real_roots(x):
    r = np.roots([1.0, 0.0, x ** 3, x])
    return sorted(float(z.real) for z in r if abs(z.imag) < 1e-7 * max(1.0, abs(z)))


def disc(x):
    return -4 * x ** 9 - 27 * x ** 2


assert abs(4 * XC ** 7 + 27) < 1e-9
assert all(disc(x) < 0 and len(real_roots(x)) == 1 for x in (XC + 0.01, -1, -0.1, 0.1, 1, 3, 30))
assert all(disc(x) > 0 and len(real_roots(x)) == 3 for x in (XC - 0.01, -2, -3, -30))
assert np.allclose(sorted(np.roots([1, 0, XC ** 3, XC]).real), [-1.5 / XC ** 2, -1.5 / XC ** 2, 3 / XC ** 2], atol=1e-4)
for x in (-1e2, -1e3):
    lo, mid, hi = real_roots(x)
    assert abs(hi / abs(x) ** 1.5 - 1) < 1e-3 and abs(lo / abs(x) ** 1.5 + 1) < 1e-3 and abs(mid * x * x + 1) < 1e-3
for x in (1e2, 1e3):
    assert abs(real_roots(x)[0] * x * x + 1) < 1e-3
for y in (1e3, -1e3):                 # x as a function of y on the ends with |y| large: x^3 y + x + y^3 = 0
    xs = [float(z.real) for z in np.roots([y, 0, 1, y ** 3]) if abs(z.imag) < 1e-7 * abs(z)]
    assert len(xs) == 1 and abs(xs[0] / abs(y) ** (2 / 3) + 1) < 1e-3
for s in (1e-2, 1e-3):
    assert abs(real_roots(s ** 3)[0] + s) < 2 * s ** 3 and abs(real_roots(-s ** 3)[-1] - s) < 2 * s ** 3
assert real_roots(0.0) == [0.0, 0.0, 0.0]        # x = 0 gives y = 0 only; y = 0 gives x = 0 only


def clip(pts):
    """The pieces of the polyline inside the window."""
    out, cur = [], []
    for p in pts:
        if abs(p[0]) <= BOX and abs(p[1]) <= BOX:
            cur.append(p)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [c for c in out if len(c) > 1]


# branch A: linear in x away from 0, and x = s^3 near 0, where the tangent is vertical
S3 = np.linspace(-0.4 ** (1 / 3), 0.4 ** (1 / 3), 121)
SA = np.concatenate([np.linspace(-BOX, -0.4, 150)[:-1], S3 ** 3, np.linspace(0.4, BOX, 120)[1:]])
A = [(x, real_roots(x)[-1]) for x in SA]
# branch B: x = XC - s^2, the upper arm read back to the fold and then the lower arm
SB = np.linspace(0, math.sqrt(XC + BOX + 0.2), 220)[1:]
UP = [(XC - s * s, real_roots(XC - s * s)[1]) for s in SB]
DOWN = [(XC - s * s, real_roots(XC - s * s)[0]) for s in SB]
FOLD = (XC, -1.5 / XC ** 2)
B = UP[::-1] + [FOLD] + DOWN
for x, y in A + B:
    assert abs(x ** 3 * y + y ** 3 + x) < 1e-6 * max(1, abs(y) ** 3)
assert all(y < 0 for x, y in B) and all(x < 0 for x, y in B)
assert all((x < 0 and y > 0) or (x > 0 and y < 0) or (x == 0 and y == 0) for x, y in A)

ALT = ("Axes x and y. An accent curve comes down from the top left, passes through the origin with a vertical "
       "tangent and runs off to the right a little below the x axis. A second accent curve in the lower left quarter "
       "has the shape of a sideways V with a rounded tip pointing right: its upper arm runs off to the left a little "
       "below the x axis and its lower arm falls off the bottom.")


@figure("g6-rsurf-klein", size=(HALF * 1.2, 2.75), alt=ALT)
def plot(c):
    c.axes(-BOX, BOX, -BOX, BOX, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], over=0.3, zero="", bare=("x-2", "x2"))
    c.label((-2, 0), "-2", pos="above", size="footnotesize", gap=2.6)
    c.label((2, 0), "2", pos="above", size="footnotesize", gap=2.6)
    for piece in clip(A) + clip(B):
        c.curve(piece, color="accent")
    c.point((0, 0), r=1.7)
    c.label((0, 0), "(0, 0)", pos="above right", size="footnotesize", halo=True)
