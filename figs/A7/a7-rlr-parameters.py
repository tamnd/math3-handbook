"""A7, Chapter 11, fig:rlr-parameters. A smooth surface with the curves x_1 = 0 and x_2 = 0 through a point.

The surface is z = h(x_1, x_2) for a polynomial h with h(0, 0) = 0. The program checks that both curves pass through the
point and that their tangent vectors there are linearly independent.
"""

import math

from mhb.figlib import WIDE, figure, tint

h = lambda a, b: 0.18 * a - 0.32 * a * a - 0.22 * b * b + 0.12 * a * b
AZ, EL = math.radians(35), math.radians(38)


def project(p):
    x, y, z = p
    u, v = x * math.cos(AZ) - y * math.sin(AZ), x * math.sin(AZ) + y * math.cos(AZ)
    return (u, v * math.sin(EL) + z * math.cos(EL))


S = [-1 + 2 * k / 40 for k in range(41)]
at = lambda a, b: (a, b, h(a, b))
E = 1e-6
t1 = [(p - q) / (2 * E) for p, q in zip(at(0, E), at(0, -E))]      # along x_1 = 0
t2 = [(p - q) / (2 * E) for p, q in zip(at(E, 0), at(-E, 0))]      # along x_2 = 0
cross = (t1[1] * t2[2] - t1[2] * t2[1], t1[2] * t2[0] - t1[0] * t2[2], t1[0] * t2[1] - t1[1] * t2[0])
assert at(0, 0) == (0, 0, 0) and math.hypot(*cross) > 0.9

ALT = ("A curved patch of a surface with a light grid. A dark curve marked x_1 = 0 and a red curve marked x_2 = 0 lie on it "
       "and cross at a marked point in the middle.")


@figure("a7-rlr-parameters", size=(WIDE * 0.6, 2.4), alt=ALT)
def parameters(c):
    line = lambda pts, **kw: c.path([project(at(a, b)) for a, b in pts], **kw)
    rim = [(s, -1) for s in S] + [(1, s) for s in S] + [(-s, 1) for s in S] + [(-1, -s) for s in S]
    c.region([project(at(a, b)) for a, b in rim], color="accent", k=0.92)
    for r in (-1, -0.75, -0.5, -0.25, 0.25, 0.5, 0.75, 1):
        line([(r, s) for s in S], color=tint("muted", 0.55), width=0.4)
        line([(s, r) for s in S], color=tint("muted", 0.55), width=0.4)
    line([(0, s) for s in S], color="accent", width=1.4)
    line([(s, 0) for s in S], color="red", width=1.4)
    c.point((0, 0), color="ink")
    c.label(project(at(0, 1)), "x_1 = 0", pos="above", size="footnotesize", color="accent")
    c.label(project(at(1, 0)), "x_2 = 0", pos="right", size="footnotesize", color="red")
