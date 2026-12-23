"""G17, Chapter 9, fig:catz-axis.

(a) The glide reflection (x, y) -> (x + 1, -y) with a point at the height 0.8, its next images and two midpoints.
(b) The map z -> 2z in the half-plane model, with its axis and a second orbit. The program computes the distances.
"""

import cmath
import math

from mhb.figlib import FULL, figure

HEIGHT = 0.8


def glide(p):
    return (p[0] + 1, -p[1])


X = [(0.0, HEIGHT)]
for _ in range(3):
    X.append(glide(X[-1]))
STEP = math.dist(X[0], X[1])
assert round(STEP, 3) == 1.887
M = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(X, X[1:])]
assert all(math.isclose(math.dist(p, q), 1) for p, q in zip(M, M[1:])) and M[1] == glide(M[0])


def hyp(z, w):
    return math.acosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))


def geodesic(z, w, n=40):
    # the circle with its centre on the real axis
    c = (abs(w) ** 2 - abs(z) ** 2) / (2 * (w - z).real)
    r, s, t = abs(z - c), cmath.phase(z - c), cmath.phase(w - c)
    return [c + r * cmath.exp(1j * (s + (t - s) * i / n)) for i in range(n + 1)]


Z = 1 + 1j
AXIS, OFF = hyp(1j, 2j), hyp(Z, 2 * Z)
assert (round(AXIS, 3), round(OFF, 3)) == (0.693, 0.962)
ALT = ("(a) A horizontal line, and a path with corners at x, gx and further points, which lie in turn above and below "
       "the line. The midpoints m and gm of its first two pieces lie on the line, at the distance 1. (b) A half-plane "
       "with a vertical line through i and 2i. The coloured part between them has the length 0.693. An arc from 1 + i "
       "to 2 + 2i has the length 0.962.")


@figure("g17-catz-axis", size=(FULL, 2.1), panels=2, share=False, ratios=(3.0, 2.3), alt=ALT)
def axis(a, b):
    a.view(-0.45, 3.45, -1.25, 1.35)
    a.path([(-0.4, 0), (3.4, 0)], color="ink", width=1.1)
    a.path(X, color="muted", width=0.8)
    a.path([M[0], X[1], M[1]], color="accent", width=2.0)
    a.path([X[0], M[0]], color="muted", width=0.8)
    for p, name, pos in ((X[0], "x", "above"), (X[1], "gx", "below"), (X[2], "g^2x", "above"), (X[3], "g^3x", "below")):
        a.point(p, name, pos=pos, r=1.8)
    a.point(M[0], "m", pos="above right", r=1.8)
    a.point(M[1], "gm", pos="above left", r=1.8)
    a.label((3.4, 0), r"\operatorname{Min}(g)", pos="above", size="footnotesize")
    b.view(-0.55, 2.95, -0.3, 2.75)
    b.path([(-0.5, 0), (2.9, 0)], color="muted", width=0.6)
    b.path([(0, 0), (0, 2.7)], color="ink", width=1.1)
    b.path([(0, 0), (2.7, 2.7)], color="muted", width=0.5, dash="dashed")
    b.path([(0, 1), (0, 2)], color="accent", width=2.0)
    b.path([(z.real, z.imag) for z in geodesic(Z, 2 * Z)], color="accent", width=2.0)
    b.label((0, 1.5), "0.693", pos="right", color="accent", size="footnotesize")
    q = geodesic(Z, 2 * Z)[20]
    b.label((q.real, q.imag), "0.962", pos="above left", color="accent", size="footnotesize")
    for p, name, pos in (((0, 1), "i", "left"), ((0, 2), "2i", "left"), ((1, 1), "1+i", "below right"),
                         ((2, 2), "2+2i", "below right")):
        b.point(p, name, pos=pos, r=1.8)
    a.caption = "a glide reflection"
    b.caption = r"$z \mapsto 2z$"
