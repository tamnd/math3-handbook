"""G7, Chapter 2, fig:pvar-five. The conic 3xy + yz - 4xz = 0 through five points, in two pictures.

Left, the piece z = 1, where the conic is y = 4x/(3x + 1). Right, the point [x : y : z] stands at the center of mass
(xA + yB + zC)/(x + y + z) of masses x, y, z at the corners A, B, C of a triangle. The point of the conic for the
parameter s is [s(3s + 1) : 4s : 3s + 1]. The program checks the five points and the parametrization.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

Q = lambda x, y, z: 3 * x * y + y * z - 4 * x * z
FIVE = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3)]
assert all(Q(*p) == 0 for p in FIVE)
point = lambda s: (s * (3 * s + 1), 4 * s, 3 * s + 1)
assert all(abs(Q(*point(s))) < 1e-9 for s in np.linspace(-5, 5, 101))
assert min(abs(np.linalg.det([a, b, c])) for i, a in enumerate(FIVE) for j, b in enumerate(FIVE[:i])
           for c in FIVE[:j]) > 0.5      # no three of the five points are on a line

A, B, C = np.array((-1.0, 0.0)), np.array((1.0, 0.0)), np.array((0.0, np.sqrt(3)))


def mass(p):
    x, y, z = p
    return (x * A + y * B + z * C) / (x + y + z)


# The masses have the sum 3s^2 + 8s + 1, which is 0 at the two values below. They cut the curve in two arcs.
S0, S1 = np.sort(np.roots([3, 8, 1]))
assert S0 < -1 / 3 < S1 < 0
BOX = (-1.45, 1.6, -0.5, 2.1)


def arc(values):
    P = [mass(point(s)) for s in values]
    return [p for p in P if BOX[0] < p[0] < BOX[1] and BOX[2] < p[1] < BOX[3]]


e = 1e-3
WITH_B = arc(np.linspace(S0 + e, S1 - e, 4001)[::8])
w0, w1 = 1 / S0, 1 / S1             # the other arc runs through s = infinity, so use w = 1/s
WITH_A = [p for p in (mass((3 + w, 4 * w, 3 * w + w * w)) for w in np.linspace(w0 + e, 60, 9001))
          if BOX[0] < p[0] < BOX[1] and BOX[2] < p[1] < BOX[3]] + arc(np.linspace(S1 + e, 1 / 60, 400)[::-1])

ALT = ("Left, a coordinate plane with a hyperbola of two branches. One branch runs through (0, 0), (1/3, 2/3) and (1, 1). "
       "Dashed asymptotes point to the points at infinity [1 : 0 : 0], to the right, and [0 : 1 : 0], up. Right, a triangle "
       "with corners A, B, C. One branch of the conic runs through C, two points inside the triangle, and A, and the "
       "other branch runs through B.")


@figure("g7-pvar-five", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def five(cs):
    a, b = cs
    a.axes(-1.8, 2.6, -1.4, 3.0, xlabel="x", ylabel="y", xticks=[-1, 1, 2], yticks=[1, 2], zero="", over=0.2)
    f = lambda x: 4 * x / (3 * x + 1)
    g = lambda y: y / (4 - 3 * y)
    a.curve([(x, f(x)) for x in np.linspace(g(-1.4), 2.6, 300)], color="accent")
    a.curve([(x, f(x)) for x in np.linspace(-1.8, g(3.0), 300)], color="accent")
    a.path([(-1 / 3, -1.4), (-1 / 3, 3.0)], color="muted", width=style.CTRL, dash="dashed")
    a.path([(-1.8, 4 / 3), (2.6, 4 / 3)], color="muted", width=style.CTRL, dash="dashed")
    a.label((2.6, 4 / 3), "[1 : 0 : 0]", pos="above left", size="footnotesize", gap=3)
    a.label((-1 / 3, 3.0), "[0 : 1 : 0]", pos="above left", size="footnotesize", gap=3)
    a.point((0, 0)), a.point((1, 1), "(1, 1)", pos="below right", size="footnotesize")
    a.point((1 / 3, 2 / 3), r"(\tfrac13, \tfrac23)", pos="below right", size="footnotesize")
    b.path([A, B, C], color="muted", width=style.CTRL, closed=True)
    b.curve(WITH_A, color="accent"), b.curve(WITH_B, color="accent")
    b.point(A, "A", pos="above left"), b.point(B, "B", pos="right"), b.point(C, "C", pos="right")
    b.point(mass((1, 1, 1)), "[1 : 1 : 1]", pos="below right", size="scriptsize", gap=5)
    b.point(mass((1, 2, 3)), "[1 : 2 : 3]", pos="left", size="scriptsize", gap=4)
