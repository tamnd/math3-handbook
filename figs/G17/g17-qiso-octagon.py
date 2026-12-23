"""G17, Chapter 2, fig:qiso-octagon.

The regular octagon P with the angles pi/4 in the disc model of the hyperbolic plane. Left: one of the 16 right triangles,
with cosh r = cot(pi/8) and cosh R = cot(pi/8)^2, so r = 1.5286 and R = 2.4485. Right: the side pairing. An arrow goes from
side j(k) to side k for k = 0, 1, 4, 5, where j(k) = k + 2.

The program checks that the motion t_k maps the corners of side j(k) to those of side k in reverse order.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

N = 8
RIN = math.acosh(1 / math.tan(math.pi / N))
ROUT = math.acosh(1 / math.tan(math.pi / N) ** 2)
assert np.isclose(RIN, 1.5286, atol=1e-4) and np.isclose(ROUT, 2.4485, atol=1e-4)


def corner(k):
    return math.tanh(ROUT / 2) * cmath.exp(2j * math.pi * (k - 0.5) / N)


def middle(k):
    return math.tanh(RIN / 2) * cmath.exp(2j * math.pi * k / N)


def rotate(t):
    return np.array([[cmath.exp(0.5j * t), 0], [0, cmath.exp(-0.5j * t)]])


def push(d):
    return np.array([[math.cosh(d / 2), math.sinh(d / 2)], [math.sinh(d / 2), math.cosh(d / 2)]], dtype=complex)


def act(m, z):
    return (m[0, 0] * z + m[0, 1]) / (m[1, 0] * z + m[1, 1])


def partner(k):
    return k + 2 if k % 4 in (0, 1) else k - 2


def motion(k):
    return rotate(2 * math.pi * k / N) @ push(2 * RIN) @ rotate(math.pi - 2 * math.pi * partner(k) / N)


def geodesic(z, w, n=24):
    """Points on the hyperbolic segment from z to w: move z to 0, take the radius, move back."""
    u = (w - z) / (1 - z.conjugate() * w)
    s = [math.tanh(math.atanh(abs(u)) * i / n) * u / abs(u) for i in range(n + 1)]
    return [(v + z) / (1 + z.conjugate() * v) for v in s]


for k in range(N):
    j = partner(k)
    assert cmath.isclose(act(motion(k), corner(j)), corner(k + 1)) and cmath.isclose(act(motion(k), corner(j + 1)), corner(k))
    assert np.isclose(abs(geodesic(corner(k), corner(k + 1))[12] - middle(k)), 0, atol=1e-12)
ALT = ("Two copies of a disc with an octagon whose sides bend towards the centre. On the left, a right triangle from the "
       "centre to the middle of a side and to a corner is shaded, with the sides r and R and two angles pi over 8. On "
       "the right the sides have the numbers 0 to 7, and four curved arrows go from side 2 to 0, 3 to 1, 6 to 4 and "
       "7 to 5, each with its two sides in one colour.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-qiso-octagon", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def octagon(a, b):
    for panel in (a, b):
        panel.view(-1.02, 1.02, -1.02, 1.02)
        panel.circle((0, 0), 1.0, color="muted", width=0.6)
    sides = [geodesic(corner(k), corner(k + 1)) for k in range(N)]
    m, c = middle(0), corner(1)
    half = geodesic(m, c)
    a.region(xy([0j] + half), color="series1", edge=None)
    for s in sides:
        a.path(xy(s), color="ink", width=1.0)
    a.path(xy([0j, m]), color="series1", width=1.1)
    a.path(xy([0j, c]), color="series1", width=1.1)
    a.path(xy(half), color="series1", width=1.4)
    a.angle((0, 0), xy([m])[0], xy([c])[0], r=20)
    # the angle at the corner: an arc from the hypotenuse to the point of the curved leg at the same distance
    fine = geodesic(c, m, 400)
    end = min(fine, key=lambda z: abs(abs(z - c) - 0.17))
    a.arc(xy([c])[0], 0.17, 180 + 22.5, math.degrees(cmath.phase(end - c)) % 360, color="ink", width=0.6)
    a.right_angle(xy([m])[0], (0, 0), xy([half[1]])[0])
    a.label((0.33, 0), "r", pos="below")
    a.label(xy([c * 0.5])[0], "R", pos=112)
    a.label(xy([0.46 * cmath.exp(1j * math.pi / 16)])[0], r"\frac{\pi}{8}", pos="center", gap=0, size="scriptsize")
    a.point((0, 0), r=1.7)
    for p in (m, c):
        a.point(xy([p])[0], r=1.7)
    colours = {0: "series1", 1: "series2", 4: "series3", 5: "series4"}
    for k, col in colours.items():
        for i in (k, partner(k)):
            b.path(xy(sides[i]), color=col, width=2.0)
        z, w = middle(partner(k)) * 0.93, middle(k) * 0.93
        q = 0.30 * (z + w)
        curve = [(1 - s) ** 2 * z + 2 * s * (1 - s) * q + s * s * w for s in np.linspace(0, 1, 30)]
        b.path(xy(curve), color=col, width=1.0, arrow="->")
    for k in range(N):
        b.label(xy([middle(k) * 1.17])[0], str(k), pos="center", gap=0, size="footnotesize")
