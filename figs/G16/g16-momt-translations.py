"""G16, Chapter 5, fig:momt-translations. A square path in the plane and its lift to the Heisenberg group.

The product is (a, s)(b, t) = (a + b, s + t + omega_0(a, b)/2). The program multiplies by (a, 0), (b, 0), (-a, 0) and
(-b, 0) from the right in small steps and asserts that the lift ends at the height omega_0(a, b) = 1.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A, B = np.array([1.0, 0.0]), np.array([0.0, 1.0])


def omega(u, v):
    return u[0] * v[1] - u[1] * v[0]


def times(x, y):
    return (x[0] + y[0], x[1] + y[1] + omega(x[0], y[0]) / 2)


N = 50
x, lift = (np.zeros(2), 0.0), [[(0.0, 0.0, 0.0)]]
for step in (A, B, -A, -B):
    side = [lift[-1][-1]]
    for _ in range(N):
        x = times(x, (step / N, 0.0))
        side.append((x[0][0], x[0][1], x[1]))
    lift.append(side)
lift = lift[1:]
assert np.allclose(lift[-1][-1], (0, 0, omega(A, B))) and omega(A, B) == 1
assert np.allclose([s[-1][2] for s in lift], [0, 0.5, 1, 1])
y = (np.zeros(2), 0.0)
for step in (A, B, -A, -B):
    y = times(y, (step, 0.0))
assert np.allclose(y[0], 0) and math.isclose(y[1], 1)


def flat(p):
    q, p2, h = np.moveaxis(np.asarray(p, float), -1, 0)
    return np.stack([1.25 * q + 0.62 * p2, -0.16 * q + 0.42 * p2 + 1.15 * h], axis=-1)


ALT = ("Two panels. On the left a shaded square whose sides are arrows that run around it counterclockwise, with the "
       "labels a, b, minus a and minus b, and a dot at the lower left corner. On the right the same square lies in a "
       "plane that is drawn in perspective. A blue path starts at its corner, rises above the square and ends "
       "straight above the start. A dashed vertical line with the label omega 0 (a, b) joins the two points.")


@figure("g16-momt-translations", size=(5.0, 2.3), panels=2, alt=ALT)
def draw(a, b):
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    a.region(sq, color="series2", k=0.75)
    for (p, q), s, pos in zip(zip(sq, sq[1:] + sq[:1]), ("a", "b", "-a", "-b"), ("below", "right", "above", "left")):
        a.path([p, q], color="series1", width=1.3, arrow="->")
        a.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), s, pos=pos)
    a.point((0, 0), color="ink", r=2.2)
    a.view(-0.45, 1.45, -0.3, 1.3)
    base = [(q, p, 0) for q, p in sq]
    b.region(flat(base), color="series2", k=0.75)
    b.path(flat(base), color="series2", width=style.VECTOR, closed=True)
    for q, p, h in ((1, 1, 0.5), (0, 1, 1)):
        b.segment(flat((q, p, 0)), flat((q, p, h)), color="muted", width=style.CTRL, dash="dashed")
    b.segment(flat((0, 0, 0)), flat((0, 0, 1)), color="ink", width=style.CTRL, dash="dashed")
    for side in lift:
        b.path(flat([side[0], side[-1]]), color="series1", width=1.3, arrow="->")
    b.point(flat((0, 0, 0)), color="ink", r=2.2)
    b.point(flat((0, 0, 1)), color="series1", r=2.2)
    b.label(flat((0, 0, 0.5)), r"\omega_0(a, b)", pos="left", size="footnotesize")
    a.caption = "in the plane"
    b.caption = "in the Heisenberg group"
