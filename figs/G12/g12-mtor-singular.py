"""G12, Chapter 8, fig:mtor-singular.

Left: the points I and -I of SU(2), as the poles of the part of S^3 that a space of dimension 3 cuts out. Right: the
torus of SU(3) with the angles theta_1 and theta_2, and the three curves of the singular elements.

The program checks the curves against the equality of two eigenvalues, that they meet exactly in the three elements of
the center, and that each other point of a curve lies on one curve only.
"""

import math

import numpy as np

from _mtor import draw, loop
from _sutw import Eye
from mhb.figlib import FULL, figure

P = 2 * math.pi
LINES = {"12": [((0, 0), (P, P))],
         "23": [((0, P / 2), (P, 0)), ((0, P), (P, P / 2))],
         "13": [((P / 2, 0), (0, P)), ((P, 0), (P / 2, P))]}


def eig(t):
    return np.exp(1j * np.array([t[0], t[1], -t[0] - t[1]]))


for name, segs in LINES.items():
    i, j = int(name[0]) - 1, int(name[1]) - 1
    for a, b in segs:
        for s in np.linspace(0, 1, 101):
            z = eig((1 - s) * np.array(a) + s * np.array(b))
            assert abs(z[i] - z[j]) < 1e-9
            k = 3 - i - j
            if abs(z[k] - z[i]) < 1e-9:
                assert np.allclose(z, z[0]) and abs(z[0] ** 3 - 1) < 1e-9
CENTER = [P / 3 * k * np.ones(2) for k in range(3)]
for t in CENTER:
    assert np.allclose(eig(t), eig(t)[0])
# outside the curves the three eigenvalues are different, and the count of the curves on a small grid agrees
n = 30
hits = sum(min(abs(z[0] - z[1]), abs(z[1] - z[2]), abs(z[0] - z[2])) < 1e-9
           for z in (eig(P / n * np.array([i, j])) for i in range(n) for j in range(n)))
assert hits == 3 * n - 2 * 3               # three circles of n points, and three points count three times
ALT = ("Left: a sphere with a dot at each pole. Right: a square with one diagonal and four other lines; three lines "
       "meet at each of two inner points and at the corners.")


@figure("g12-mtor-singular", size=(0.95 * FULL, 2.7), panels=2, share=False, alt=ALT)
def picture(l, r):
    eye = Eye()
    ex, ey, ez = np.eye(3)
    l.circle((0, 0), 1, color="ink", width=0.8)
    for t in (60, 90, 120):
        a = math.radians(t)
        draw(l, eye, loop(math.cos(a) * ez, math.sin(a) * ex, math.sin(a) * ey))
    for s, name, pos in ((1, "I", "above"), (-1, "-I", "below")):
        l.point(eye.page(s * ez), color="accent", r=2.4)
        l.label(eye.page(s * ez), name, pos=pos, gap=6)
    r.path([(0, 0), (P, 0), (P, P), (0, P)], closed=True, color="ink", width=0.8)
    for segs in LINES.values():
        for a, b in segs:
            r.path([a, b], color="accent", width=1.1)
    for a in ((0, 0), (P, 0), (0, P), (P, P), CENTER[1], CENTER[2]):
        r.point(a, r=2.2)
    r.label(CENTER[1], r"\omega I", pos=8, gap=10, size="footnotesize")
    r.label(CENTER[2], r"\omega^2 I", pos=8, gap=11, size="footnotesize")
    r.label((0, 0), "I", pos="below left", gap=4, size="footnotesize")
    r.label((P, P), r"\theta_1 = \theta_2", pos="above", gap=5, size="footnotesize")
    r.label((0, P / 2), r"\theta_2 = \theta_3", pos="left", gap=4, size="footnotesize")
    r.label((P / 2, 0), r"\theta_1 = \theta_3", pos="below", gap=4, size="footnotesize")
    l.caption, r.caption = "in $SU(2)$", "in the torus of $SU(3)$"
