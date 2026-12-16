"""N5, Chapter 4, fig:cif-taylor-disc.

The function f(z) = 1/(1 + z^2) is holomorphic on C minus {i, -i}. The largest disc about a point a in this region
has the radius dist(a, {i, -i}), and Cauchy's formula shows that the Taylor series about a converges on that disc. For
a = 0 the radius is 1, although f is smooth on the whole real line. For a = 1.5 the radius is sqrt(1.5^2 + 1) = 1.80.

The method: the program computes the two radii and checks that each circle passes through i and -i.
"""

import math

from mhb.figlib import FULL, figure

CENTRES = (0.0, 1.5)
RADII = [min(abs(a - 1j), abs(a + 1j)) for a in CENTRES]
assert RADII[0] == 1 and abs(RADII[1] - math.sqrt(3.25)) < 1e-12
for a, r in zip(CENTRES, RADII):
    assert abs(abs(a - 1j) - r) < 1e-12 and abs(abs(a + 1j) - r) < 1e-12
ALT = ("The complex plane with two points marked as holes, i and minus i. A disc of radius 1 about 0 and a larger "
       "disc of radius about 1.8 about the point 1.5; both circles pass through the two holes.")


@figure("n5-cif-taylor-disc", size=(FULL * 0.55, 2.4), alt=ALT)
def taylor_disc(c):
    c.view(-1.5, 3.6, -2.05, 2.15)
    c.axes(-1.4, 3.4, -1.95, 1.95, xlabel="x", ylabel="y", xticks=[2, 3], yticks=[])
    c.circle((0, 0), RADII[0], color="series1", width=1.0)
    c.region([(RADII[1] * math.cos(t / 50 * math.pi) + 1.5, RADII[1] * math.sin(t / 50 * math.pi))
              for t in range(100)], color="series2")
    c.circle((1.5, 0), RADII[1], color="series2", width=1.0)
    c.point((0, 0), color="series1")
    c.point((1.5, 0), label="1.5", pos="below", color="series2")
    c.point((0, 1), label="i", pos="above left", hollow=True)
    c.point((0, -1), label="-i", pos="below left", hollow=True)
