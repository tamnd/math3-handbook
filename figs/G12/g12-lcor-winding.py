"""G12, Chapter 4, fig:lcor-winding.

The closed path R(4 pi t) D R(-2 pi t) D^(-1) in SL(2, R) with D = diag(3, 1/3). (a) The points (a + d, c - b)/2. (b) The
angle, lifted to the line, with the 24 steps of the algorithm.

The program checks that the points stay outside the open unit disc, that the path is closed, that no step changes the
angle by pi/2 or more, and that the winding number is 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

D = np.diag([3, 1 / 3])
rot = lambda t: np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
path = lambda t: rot(4 * math.pi * t) @ D @ rot(-2 * math.pi * t) @ np.linalg.inv(D)


def lifted(n):
    """The points (a + d, c - b)/2 and the lifted angles at n + 1 times."""
    ps, th = [], [0.0]
    for t in np.linspace(0, 1, n + 1):
        (a, b), (c, d) = path(t)
        z = complex(a + d, c - b) / 2
        assert math.isclose(a * d - b * c, 1) and abs(z) > 1 - 1e-12
        if ps:
            step = np.angle(z / ps[-1])
            assert abs(step) < math.pi / 2
            th.append(th[-1] + step)
        ps.append(z)
    return ps, th


FINE, COARSE = lifted(480), lifted(24)
for ps, th in (FINE, COARSE):
    assert np.isclose(ps[0], 1) and np.isclose(ps[-1], 1) and math.isclose(th[-1], 2 * math.pi)
assert -0.5 < min(FINE[1]) < -0.2 and np.allclose(FINE[1][::20], COARSE[1])
ALT = ("On the left the unit disc and a closed curve that runs around it once. The curve has a small loop on the "
       "right and one on the left, and it touches the disc there. On the right the angle as a function of t from 0 "
       "to 1. It first falls a little below 0, then rises with a small dip at pi, goes a little above 2 pi and ends "
       "at 2 pi. Dots mark 25 times.")


@figure("g12-lcor-winding", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def winding(l, r):
    l.circle((0, 0), 1, color="muted", width=0.5, fill=tint("ink", 0.92))
    l.path([(-3.9, 0), (4.2, 0)], color="ink", width=0.5, arrow="->")
    l.path([(0, -5.1), (0, 5.5)], color="ink", width=0.5, arrow="->")
    l.label((4.2, 0), r"\tfrac12(a + d)", pos="right", gap=3, size="footnotesize")
    l.label((0, 5.5), r"\tfrac12(c - b)", pos="right", gap=4, size="footnotesize")
    l.path([(z.real, z.imag) for z in FINE[0]], color="accent", width=1.3)
    for z in COARSE[0]:
        l.point((z.real, z.imag), color="accent", r=1.3)
    l.point((1, 0), "I", pos="below left", gap=3, r=2.0)
    w, h = 4.0, 3.2 / (2 * math.pi)
    r.path([(0, 0), (w + 0.45, 0)], color="ink", width=0.5, arrow="->")
    r.path([(0, -0.35), (0, 3.75)], color="ink", width=0.5, arrow="->")
    r.label((w + 0.45, 0), "t", pos="above", gap=4)
    r.label((0, 3.75), r"\theta", pos="right", gap=4)
    for y, name in ((math.pi, r"\pi"), (2 * math.pi, r"2\pi")):
        r.path([(0, y * h), (w, y * h)], color="light", width=0.4)
        r.label((0, y * h), name, pos="left", gap=4)
    r.path([(w, 0), (w, 3.2)], color="light", width=0.4)
    r.label((w, 0), "1", pos="below", gap=4)
    r.label((0, 0), "0", pos="left", gap=4)
    r.path([(w * k / 480, h * a) for k, a in enumerate(FINE[1])], color="accent", width=1.3)
    for k, a in enumerate(COARSE[1]):
        r.point((w * k / 24, h * a), color="accent", r=1.5)
