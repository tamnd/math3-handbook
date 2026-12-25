"""G6, Chapter 6, fig:rroc-flexes. The real points and the real flexes of the Klein quartic x^3 y + y^3 z + z^3 x = 0.

The plane x + y + z = 1 is drawn so that the coordinate points are the corners of an equilateral triangle, so that
(x : y : z) -> (y : z : x) is a rotation by a third of a turn. The line x + y + z = 0 contains no real point of the
curve, so the picture shows all of them. The program checks that each ray from the centre meets the curve once, finds the
real flexes as the zeros of the determinant of the second derivatives, and finds six of them: the three coordinate
points and three more, which the rotation permutes.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

U = np.array([1, -0.5, -0.5]) / math.sqrt(1.5)
V = np.array([0, 1, -1]) / math.sqrt(2)
CENTRE = np.ones(3) / 3


def form(p):
    x, y, z = p
    return x ** 3 * y + y ** 3 * z + z ** 3 * x


def hessian(p):
    x, y, z = p
    return np.linalg.det([[6 * x * y, 3 * x * x, 3 * z * z], [3 * x * x, 6 * y * z, 3 * y * y],
                          [3 * z * z, 3 * y * y, 6 * z * x]])


def on_ray(t):
    """The points of the curve on the ray from the centre in the direction t."""
    d = math.cos(t) * U + math.sin(t) * V
    s = np.arange(5.0)
    r = np.roots(np.polyfit(s, [form(CENTRE + a * d) for a in s], 4))
    out = [CENTRE + q.real * d for q in r if abs(q.imag) < 1e-9 and q.real > 0]
    assert len(out) == 1
    return out[0]


def flat(p):
    d = np.asarray(p, float) - CENTRE
    a, b = float(d @ U), float(d @ V)                # turned so that (1 : 0 : 0) is at the top
    return (-b, a)


# on x + y + z = 0 the form is -(x^2 + xy + y^2)^2, which is not 0 for a real point
for x, y in ((1.0, 0.0), (0.3, -1.1), (-2.0, 0.7)):
    assert abs(form((x, y, -x - y)) + (x * x + x * y + y * y) ** 2) < 1e-9
TS = np.linspace(0, 2 * math.pi, 721) + 0.001
CURVE = [on_ray(t) for t in TS]
FLEX = []
for t0, t1 in zip(TS[:-1], TS[1:]):
    a, b = hessian(on_ray(t0)), hessian(on_ray(t1))
    if a * b < 0:
        for _ in range(50):
            m = (t0 + t1) / 2
            if a * hessian(on_ray(m)) <= 0:
                t1 = m
            else:
                t0 = m
        FLEX.append(on_ray((t0 + t1) / 2))
assert len(FLEX) == 6
E3 = np.eye(3)
assert all(min(np.linalg.norm(f - e) for f in FLEX) < 1e-6 for e in E3)
assert all(min(np.linalg.norm(np.roll(f, 1) - h) for h in FLEX) < 1e-6 for f in FLEX)
# the tangent line at (0 : 1 : 0) is z = 0, at (1 : 0 : 0) it is y = 0, and at (0 : 0 : 1) it is x = 0
TANGENT = [(E3[1], E3[0]), (E3[0], E3[2]), (E3[2], E3[1])]
NAMES = {0: ("(1 : 0 : 0)", "right", (0.02, 0.03)), 1: ("(0 : 1 : 0)", "above left", (0, 0)),
         2: ("(0 : 0 : 1)", "right", (0.14, -0.15))}

ALT = ("A closed curve with three long rounded lobes and a dent between each two of them, like a propeller. Three "
       "straight lines, tangent to it, form a triangle in the middle. Six dots lie on it. Three of them are the "
       "corners of the triangle of the lines, marked with their coordinates.")


@figure("g6-rroc-flexes", size=(FULL * 0.6, 2.6), alt=ALT)
def plot(c):
    for p, q in TANGENT:
        d = q - p
        c.segment(flat(p - 0.7 * d), flat(q + 0.45 * d), color="muted", width=0.7)
    c.curve([flat(p) for p in CURVE], color="accent", width=1.3)
    for f in FLEX:
        c.point(flat(f), r=2.2)
    for k, (name, pos, (dx, dy)) in NAMES.items():
        x, y = flat(E3[k])
        c.label((x + dx, y + dy), name, pos=pos, size="footnotesize", gap=5)
