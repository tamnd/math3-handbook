"""N5, Chapter 8, fig:harm-flow.

The streamlines psi = c of the flow Phi(z) = z + 1/z around the unit disc, psi = y - y/(x^2 + y^2), for
c = 0, +-0.25, +-0.5, +-1, +-1.5. For c != 0 the program solves psi = c for y by bisection outside the disc, where
psi is increasing in |y|. The stagnation points are +-1, and the speed |1 - 1/z^2| at +-i is 2.

The method: the program checks psi = c on each streamline, the stagnation points and the speed at i.
"""

import math

from mhb.figlib import HALF, figure

CS = [0.25, 0.5, 1.0, 1.5]
X0, X1 = -3.0, 3.0


def psi(x, y):
    return y - y / (x * x + y * y)


def solve(x, c):
    lo = max(0.0, 1 - x * x) ** 0.5 + 1e-12
    hi = c + 2.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if psi(x, mid) < c:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


XS = [X0 + (X1 - X0) * k / 600 for k in range(601)]
LINES = {c: [(x, solve(x, c)) for x in XS] for c in CS}
for c, pts in LINES.items():
    assert all(abs(psi(x, y) - c) < 1e-9 for x, y in pts)
assert abs(1 - 1 / 1 ** 2) == 0 and abs(abs(1 - 1 / (1j) ** 2) - 2) < 1e-15
ALT = ("The unit disc, tinted, in the middle. Horizontal streamlines come from the left, bend around the disc above "
       "and below, and straighten again on the right. They crowd together over the top and the bottom of the disc. "
       "The horizontal axis outside the disc and the circle form one streamline, with dots at -1 and 1.")


@figure("n5-harm-flow", size=(HALF, 1.9), aspect="equal", alt=ALT)
def flow(a):
    a.view(-3.1, 3.1, -2.1, 2.1)
    a.region([(math.cos(2 * math.pi * t / 100), math.sin(2 * math.pi * t / 100)) for t in range(100)],
             color="muted", k=0.8)
    a.circle((0, 0), 1, color="series1", width=0.8)
    a.segment((X0, 0), (-1, 0), color="series1", width=0.8)
    a.segment((1, 0), (X1, 0), color="series1", width=0.8)
    for c, pts in LINES.items():
        a.curve(pts, color="series1", width=0.8)
        a.curve([(x, -y) for x, y in pts], color="series1", width=0.8)
    a.point((-1, 0), "-1", pos="below left")
    a.point((1, 0), "1", pos="below right")
