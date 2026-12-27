"""N24, Chapter 7, fig:siec-wing. The flow around a thin plate at a small angle, and the vortex sheet that makes it.

For U = 1 the complex velocity u - iv of the first solution is 1 - i alpha sqrt((z - 1)/(z + 1)). The lines of the flow are
computed step by step from it. The program checks that the stream function is constant on each line, and it compares the
velocity with the sum over the vortices.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ALPHA = 0.2
X, Y = 1.9, 1.05


def velocity(z):
    """u - iv."""
    return 1 - 1j * ALPHA * cmath.sqrt(z - 1) / cmath.sqrt(z + 1)


def stream(z):
    r = cmath.sqrt(z - 1) * cmath.sqrt(z + 1)
    return (z - 1j * ALPHA * (r - cmath.log(z + r))).imag


def strength(x):
    return 2 * ALPHA * math.sqrt((1 - x) / (1 + x))


def trace(z, direction, inside, h=0.004):
    """The line through z, forward (1) or backward (-1), with steps of the length h (Runge and Kutta)."""
    def unit(p):
        w = velocity(p).conjugate()
        return direction * w / abs(w)

    pts = [z]
    while inside(z) and len(pts) < 3000:
        k = unit(z)
        k = unit(z + h / 2 * k)
        z = z + h * k
        pts.append(z)
    return pts


# The sum over the vortices, with t = cos(theta), gives the same velocity.
for _z in (0.3 + 0.4j, -1.5 - 0.2j, 1.2 + 0.1j):
    _n = 4000
    _s = 0
    for _i in range(_n):
        _t = math.cos(math.pi * (_i + 0.5) / _n)
        _s += math.pi / _n * 2 * ALPHA * (1 - _t) / (_z - _t)
    assert abs(1 - 1j * ALPHA + 1j * _s / (2 * math.pi) - velocity(_z)) < 1e-6


def box(z):
    return abs(z.real) <= X and abs(z.imag) <= Y


STAG = (ALPHA ** 2 - 1) / (ALPHA ** 2 + 1)                  # the velocity is 0 below the plate at this point
assert abs(velocity(complex(STAG, -1e-9))) < 1e-6
LINES = []
_z = complex(-X, 0)
MID = -stream(_z)                                            # stream is about y - MID on the left side
for _k in range(-2, 10):
    if _k:
        _y = MID + 0.165 * _k
        LINES.append(trace(complex(-X, _y), 1, box))
        _v = [stream(p) for p in LINES[-1]]
        assert max(_v) - min(_v) < 2e-3
        assert _v[0] * _k > 0                                 # the lines with k > 0 go over the plate
FRONT = trace(complex(STAG, -0.004), -1, box)
REAR = trace(complex(1.004, 0), 1, box)
assert abs(stream(FRONT[-1])) < 6e-3 and abs(stream(REAR[-1])) < 6e-3

ALT = ("Two panels with a plate, drawn as a thick horizontal segment. Left, lines of a flow from left to right. They rise in "
       "front of the plate, bend around its front edge, and leave the rear edge without a bend. Right, ten circles on the "
       "plate. The circle at the front is the largest one, and they shrink to a very small one at the rear. An arrow shows "
       "that they turn clockwise.")


@figure("n24-siec-wing", size=(FULL * 0.95, 1.9), panels=2, alt=ALT)
def wing(left, right):
    for c in (left, right):
        c.view(-X, X, -Y, Y)
        c.segment((-1, 0), (1, 0), color="ink", width=2.2)
    for pts in LINES:
        c = left
        c.curve([(p.real, p.imag) for p in pts[::12] + [pts[-1]]], color="series1", width=0.8)
        i = min(range(len(pts)), key=lambda j: abs(pts[j].real - 1.45))
        if pts[-1].real > 1.6:
            c.path([(p.real, p.imag) for p in (pts[i - 8], pts[i])], color="series1", width=0.8, arrow="->")
    for pts in (FRONT, REAR):
        left.curve([(p.real, p.imag) for p in pts[::12] + [pts[-1]]], color="series2", width=0.8)
    n = 10
    for i in range(n):
        x = -1 + (2 * i + 1) / n
        r = 0.085 * math.sqrt(strength(x))                     # the area shows the strength
        right.circle((x, 0), r, color="series1", width=1.0, fill="white")
    x, r = -0.9, 0.24
    right.polyline([(x + r * math.cos(a), r * math.sin(a)) for a in [math.radians(150 - 6 * j) for j in range(21)]],
                   color="series2", width=1.0, arrow="->")
    right.label((x + r * math.cos(0.9), r * math.sin(0.9)), r"\gamma", pos="right", color="series2", gap=3)
    right.label((-1, 0), "-1", pos="below", size="footnotesize", gap=12)
    right.label((1, 0), "1", pos="below", size="footnotesize", gap=12)
