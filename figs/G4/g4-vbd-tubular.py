"""G4, Chapter 6, fig:vbd-tubular.

Two panels. The ellipse x^2/4 + y^2 = 1, parametrized as (2 cos t, sin t), with its unit normal
n(t) = (cos t, 2 sin t) / |(cos t, 2 sin t)| and the normal segments from p - eps n to p + eps n at 48 points.
(a) eps = 0.4: the segments do not meet, and their ends trace the two edges of the tube. (b) eps = 0.9: the inner
halves of the segments near the ends (+-2, 0) of the long axis cross each other.

The program checks that the smallest radius of curvature of the ellipse is b^2/a = 0.5, at t = 0 and t = pi, that
no two of the 48 segments of (a) meet, and that some two of (b) meet.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def ell(t):
    return np.array([2 * math.cos(t), math.sin(t)])


def nrm(t):
    v = np.array([math.cos(t), 2 * math.sin(t)])
    return v / np.linalg.norm(v)


def radius(t):
    return (4 * math.sin(t) ** 2 + math.cos(t) ** 2) ** 1.5 / 2


RAD = [radius(t) for t in np.linspace(0, 2 * math.pi, 3601)]
assert abs(min(RAD) - 0.5) < 1e-9 and abs(radius(0) - 0.5) < 1e-12 and abs(radius(math.pi) - 0.5) < 1e-12
TS = np.linspace(0, 2 * math.pi, 48, endpoint=False)


def segs(eps):
    return [(ell(t) - eps * nrm(t), ell(t) + eps * nrm(t)) for t in TS]


def cross(s1, s2):
    (p, q), (r, s) = s1, s2
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if abs(d) < 1e-14:
        return False
    u = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    v = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    return 0 <= u <= 1 and 0 <= v <= 1


def meets(ss):
    return any(cross(ss[i], ss[j]) for i in range(len(ss)) for j in range(i + 1, len(ss)))


SMALL, BIG = segs(0.4), segs(0.9)
assert not meets(SMALL)
assert meets(BIG)
FINE = np.linspace(0, 2 * math.pi, 241)
ALT = ("Two panels, each with a horizontal ellipse and short line segments across it at right angles. On the left "
       "the segments are short and do not touch each other, and two thin curves join their ends inside and outside. "
       "On the right the segments are longer, and near the left and right ends of the ellipse their inner halves "
       "cross each other.")


def draw(c, ss, edges, eps):
    c.view(-3.0, 3.0, -2.0, 2.0)
    for p, q in ss:
        c.path([p, q], color="series1", width=0.5)
    c.path([ell(t) for t in FINE], color="ink", width=0.9)
    if edges:
        for sgn in (1, -1):
            c.path([ell(t) + sgn * eps * nrm(t) for t in FINE], color="series1", width=0.4, dash="dashed")


@figure("g4-vbd-tubular", size=(FULL, 1.9), panels=2, alt=ALT)
def tubular(a, b):
    draw(a, SMALL, True, 0.4)
    a.label((0, -1.45), "\\varepsilon = 0.4", pos="below", size="footnotesize")
    draw(b, BIG, False, 0.9)
    b.label((0, -1.95), "\\varepsilon = 0.9", pos="below", size="footnotesize")
