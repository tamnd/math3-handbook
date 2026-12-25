"""G8, Chapter 6, fig:hori-conformal.

The unit disc with two metrics and eight rays from 0. (a) The metric of the plane, with the circle of radius 1/2. The
points at the distance 1 are not in the disc. (b) The metric 4|dx|^2/(1 - |x|^2)^2, in which the point at the Euclidean
radius s has the distance 2 artanh(s) from 0. The circles at the distances 1, 2, 3, 4 have the radii tanh(k/2) =
0.462, 0.762, 0.905, 0.964. The dots at the distances 1, ..., 5 lie on the rays.

The program checks these radii by adding up the length of a ray.
"""

import math

from mhb.figlib import FULL, figure

R = [math.tanh(k / 2) for k in range(1, 6)]
assert [round(r, 3) for r in R[:4]] == [0.462, 0.762, 0.905, 0.964]
for k, r in enumerate(R, 1):
    n = 20000
    s = sum(2 / (1 - ((i + 0.5) * r / n) ** 2) * r / n for i in range(n))
    assert abs(s - k) < 1e-4
ALT = ("Two discs with eight rays from the centre. The left one has one inner circle and hollow points on the "
       "boundary. The right one has four circles that crowd towards the boundary, with a dot on each ray for each "
       "circle and one more dot outside the last circle.")


def disc(ax):
    ax.circle((0, 0), 1, color="muted", width=0.8, dash="dashed")
    for j in range(8):
        c, s = math.cos(j * math.pi / 4), math.sin(j * math.pi / 4)
        ax.path([(0, 0), (c, s)], color="muted", width=0.6)
        yield c, s


@figure("g8-hori-conformal", size=(FULL, 2.5), panels=2, share=True, alt=ALT)
def picture(a, b):
    for c, s in disc(a):
        a.point((c, s), hollow=True, r=1.4)
    a.circle((0, 0), 0.5, color="accent", width=1.0)
    a.point((0, 0), r=1.4)
    for c, s in disc(b):
        for k, r in enumerate(R):
            b.point((r * c, r * s), r=1.2 if k < 3 else 0.8)
    for r in R[:4]:
        b.circle((0, 0), r, color="accent", width=1.0)
    b.point((0, 0), r=1.4)
