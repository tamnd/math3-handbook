"""G8, Chapter 2, fig:lcc-loop.

Left: the square with the corners (phi, theta), (phi + s, theta), (phi + s, theta + t), (phi, theta + t) on the unit
sphere, with phi = 60 degrees and s = t = 0.4, and a unit vector carried along d_phi first and then along d_theta, back
to the start. The picture is the orthogonal projection to the tangent plane at the start, where the angle between the
first and the last vector is the true one. Right: the angle divided by st for s = t between 0.025 and 0.4.

The program solves the equation of transport on the four sides and checks the angle against the enclosed area
t (cos phi - cos(phi + s)), and that the quotient at s = 0.025 is within 0.01 of sin 60 = 0.8660. The numbers: the
angle is 0.1507 = 8.6 degrees for s = t = 0.4, and the quotient is then 0.942.
"""

import math

import numpy as np

from g8lcckit import east, north, sphere, transport, turn
from mhb.figlib import FULL, figure

PHI = math.pi / 3
P0 = sphere(PHI, 0)
SOUTH, EAST = -north(PHI, 0), east(0)


def sides(s):
    return [lambda t: sphere(PHI + s * t, 0), lambda t: sphere(PHI + s, s * t),
            lambda t: sphere(PHI + s * (1 - t), s), lambda t: sphere(PHI, s * (1 - t))]


def around(s, v, n=400):
    """The transported vectors on the four sides of the square of side s, as a list of (curve, vectors)."""
    out = []
    for c in sides(s):
        S = transport(c, v, 0, 1, n)
        out.append((c, S))
        v = S[-1]
    return out


V0 = math.cos(0.45) * EAST - math.sin(0.45) * SOUTH
QS = []
for s in (0.4, 0.3, 0.2, 0.1, 0.05, 0.025):
    a = turn(V0, around(s, V0)[-1][1][-1], P0)
    assert abs(a - s * (math.cos(PHI) - math.cos(PHI + s))) < 1e-7
    QS.append((s, a / s ** 2))
assert abs(QS[0][1] * 0.16 - 0.1507) < 5e-5 and abs(QS[0][1] - 0.942) < 5e-4
assert abs(math.degrees(QS[0][1] * 0.16) - 8.6) < 0.05
assert abs(QS[-1][1] - math.sin(PHI)) < 0.01
ALT = ("Two panels. On the left, a square of coordinate lines on a sphere with arrows along its sides. At the first "
       "corner the arrow that comes back is turned by a small angle from the first arrow. On the right, six points of "
       "a quotient against the side of the square. They go down to the level 0.866 as the side goes to 0.")


def flat(p):
    d = np.asarray(p, float) - P0
    return np.array([d @ EAST, -(d @ SOUTH)])


@figure("g8-lcc-loop", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def loop(a, b):
    for k in range(-1, 6):
        a.path([flat(sphere(PHI + 0.1 * k, t)) for t in np.linspace(-0.1, 0.6, 21)], color="light", width=0.5)
    for k in range(-1, 7):
        a.path([flat(sphere(PHI + p, 0.1 * k)) for p in np.linspace(-0.1, 0.5, 21)], color="light", width=0.5)
    run = around(0.4, V0)
    for c, S in run:
        a.curve([flat(c(t)) for t in np.linspace(0, 1, 21)], color="ink", width=0.8)
        a.arrow(flat(c(0.44)), flat(c(0.56)), width=0.8)
    L = 0.17
    for i, (c, S) in enumerate(run):
        for f in (0.0, 0.5) if i else (0.5,):
            p, v = c(f), S[int(f * 400)]
            a.arrow(flat(p), flat(p + L * v), color="accent", width=0.7)
    a.arrow((0, 0), flat(P0 + L * V0), color="ink", width=1.1)
    a.arrow((0, 0), flat(P0 + L * run[-1][1][-1]), color="accent", width=1.5)
    a.point((0, 0), r=1.7)
    a.label(flat(sphere(PHI + 0.2, 0)), r"\partial_\varphi", pos="left", size="footnotesize", gap=4)
    a.label(flat(sphere(PHI + 0.4, 0.22)), r"\partial_\theta", pos="below", size="footnotesize", gap=4)

    def at(s, q):
        return np.array([5 * s, 12 * (q - 0.84)])

    b.axes(0, 2.2, 0, 1.5, xlabel="s = t", ylabel="", xticks=[0.5, 1, 1.5, 2], xticklabels=["0.1", "0.2", "0.3", "0.4"],
           yticks=[12 * (q - 0.84) for q in (0.86, 0.88, 0.90, 0.92, 0.94)],
           yticklabels=["0.86", "0.88", "0.90", "0.92", "0.94"], zero="", over=0.15)
    b.path([at(0, math.sin(PHI)), at(0.43, math.sin(PHI))], color="muted", width=0.7, dash="dashed")
    b.label(at(0.33, math.sin(PHI)), r"\sin 60^\circ", pos="below", size="footnotesize", gap=3)
    b.curve([at(s, (math.cos(PHI) - math.cos(PHI + s)) / s) for s in np.linspace(0.002, 0.42, 60)], color="accent",
            width=0.8)
    for s, q in QS:
        b.point(at(s, q), color="accent", r=1.7)
