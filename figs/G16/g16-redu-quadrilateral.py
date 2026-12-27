"""G16, Chapter 6, fig:redu-quadrilateral. Quadrilaterals with the sides 1, 2, 2, 2.5, and the sphere of their shapes.

The diagonal is d = 2. The triangle of the first two sides is bent around it by 0, 90, 180 and 270 degrees. The
program asserts the side lengths and the sum, and that the diagonal can have the lengths from 1 to 3.
"""

import math

import numpy as np

from mhb.figlib import figure, style

L = (1.0, 2.0, 2.0, 2.5)
D = 2.0
BALL = 1.5      # the scale of the sphere in the right panel
COLORS = ("series1", "series2", "series5", "series4")
EL, AZ = math.radians(24), math.radians(-24)
flat = lambda p: np.stack([math.cos(AZ) * p[..., 0] - math.sin(AZ) * p[..., 1],
                           math.cos(EL) * p[..., 2]
                           + math.sin(EL) * (math.sin(AZ) * p[..., 0] + math.cos(AZ) * p[..., 1])], axis=-1)


def apex(d, p, q):
    x = (d * d + p * p - q * q) / (2 * d)
    return x, math.sqrt(max(0.0, p * p - x * x))


def corners(t):
    """The corners A, B, C, E with AB = 1, BC = 2, CE = 2, EA = 2.5 and AC = d on the first axis."""
    x, y = apex(D, L[0], L[1])
    u, v = apex(D, L[3], L[2])
    return np.array([[0, 0, 0], [x, y * math.cos(t), y * math.sin(t)], [D, 0, 0], [u, v, 0]])


SHAPES = [corners(t) for t in (0, math.pi / 2, math.pi, 3 * math.pi / 2)]
for c in SHAPES:
    side = np.roll(c, -1, axis=0) - c
    assert np.allclose(np.linalg.norm(side, axis=1), L) and np.allclose(side.sum(axis=0), 0)
    assert math.isclose(np.linalg.norm(side[0] + side[1]), D)
LOW, HIGH = max(abs(L[0] - L[1]), abs(L[2] - L[3])), min(L[0] + L[1], L[2] + L[3])
assert (LOW, HIGH) == (1.0, 3.0)

ALT = ("Two panels. The left panel shows four quadrilaterals in space with a dashed diagonal. A shaded triangle on the "
       "diagonal is turned further from one to the next, in the colors blue, orange, red and purple. The right panel "
       "shows a sphere between the heights 1 and 3 with a horizontal circle at the height 2 and four dots in the same "
       "colors on it.")


@figure("g16-redu-quadrilateral", size=(5.3, 2.3), panels=2, alt=ALT)
def draw(a, b):
    for i, (c, col) in enumerate(zip(SHAPES, COLORS)):
        q = flat(c) + np.array([3.0 * (i % 2), -1.75 * (i // 2)])
        a.region(q[[0, 1, 2]], color=col, k=0.8)
        a.path(q[[2, 3, 0]], color="ink", width=1.1)
        a.path(q[[0, 1, 2]], color=col, width=1.3)
        a.path(q[[0, 2]], color="muted", width=style.VECTOR, dash="dashed")
        for p in q:
            a.point(p, color="ink", r=1.4)
    tilt = math.radians(20)
    view = np.array([math.cos(tilt), 0, math.sin(tilt)])
    f = lambda p: np.stack([p[..., 1], -math.sin(tilt) * p[..., 0] + math.cos(tilt) * p[..., 2]], axis=-1)
    ring = lambda w: BALL * f(np.stack([np.cos(w), np.sin(w), 0 * w], axis=-1))
    b.circle((0, 0), BALL, color="ink", width=style.VECTOR)
    h = math.pi / 2
    b.path(ring(np.linspace(h, 3 * h, 60)), color="muted", width=style.CTRL, dash="dashed")
    b.path(ring(np.linspace(-h, h, 60)), color="ink", width=style.VECTOR)
    for k, col in enumerate(COLORS):
        w = math.radians(35) + k * h
        x = np.array([math.cos(w), math.sin(w), 0])
        b.point(BALL * f(x), color=col, r=2.4, hollow=bool(view @ x < 0))
    for z in (-1, 1):
        b.point(BALL * f(np.array([0, 0, z])), color="ink", r=1.8, hollow=z < 0)
    b.path([(2.0, -1.65), (2.0, 1.85)], color="ink", width=style.VECTOR, arrow="->")
    for z, s in ((-1, "1"), (0, "2"), (1, "3")):
        y = BALL * z * math.cos(tilt)
        b.segment((1.94, y), (2.06, y), color="ink", width=style.VECTOR)
        b.label((2.06, y), s, pos="right", size="footnotesize")
    b.label((2.0, 1.85), "d", pos="right")
    b.view(-1.6, 2.5, -1.75, 2.0)
    a.caption = "four shapes with $d = 2$"
    b.caption = "the space of all shapes"
