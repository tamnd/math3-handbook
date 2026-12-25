"""A8, Chapter 10, fig:fsi-rotation. The rotation of order 3 has no real eigenline, and two complex ones.

The program checks that R^3 = 1, that the trace of R is -1 = omega + omega^2, that the characteristic polynomial of R
has a negative discriminant (so R moves every real line, as the left panel shows for three lines), and that
R(1, -i) = omega (1, -i) and R(1, i) = omega^2 (1, i). On a complex line, multiplication by omega is the turn by
120 degrees, and by omega^2 the turn by 240 degrees, which the right panel draws.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

S3 = math.sqrt(3)
R = np.array([[-0.5, -S3 / 2], [S3 / 2, -0.5]])
W = cmath.exp(2j * math.pi / 3)
assert np.allclose(R @ R @ R, np.eye(2))
assert abs(np.trace(R) - (W + W * W)) < 1e-12
assert np.trace(R) ** 2 - 4 * np.linalg.det(R) < 0
V1, V2 = np.array([1, -1j]), np.array([1, 1j])
assert np.allclose(R @ V1, W * V1) and np.allclose(R @ V2, W * W * V2)
# R moves each of the lines drawn on the left.
LINE = 20.0
for k in range(3):
    d = np.array([math.cos(math.radians(LINE + 120 * k)), math.sin(math.radians(LINE + 120 * k))])
    e = R @ d
    assert abs(d[0] * e[1] - d[1] * e[0]) > 0.5
    assert np.allclose(e, [math.cos(math.radians(LINE + 120 * (k + 1))), math.sin(math.radians(LINE + 120 * (k + 1)))])
# Multiplication by omega on C is the turn by 120 degrees.
assert abs(cmath.phase(W) - 2 * math.pi / 3) < 1e-12

ALT = ("Left: the real plane with a line l through 0 and its images R l and R squared l, three different lines; an "
       "arrow turns l by 120 degrees to R l. Right: the two complex lines spanned by (1, minus i) and (1, i), drawn "
       "as discs; on the first, R turns a vector by 120 degrees, multiplication by omega; on the second by 240 "
       "degrees, drawn as 120 degrees clockwise, multiplication by omega squared.")


@figure("a8-fsi-rotation", size=(FULL, 2.2), alt=ALT)
def rotation(c):
    o = (2.2, 0.0)
    c.circle(o, 1.2, color="light", width=0.4)
    names = ["\\ell", "R\\ell", "R^2\\ell"]
    for k in range(3):
        a = math.radians(LINE + 120 * k)
        d = (math.cos(a), math.sin(a))
        c.segment((o[0] - 1.6 * d[0], o[1] - 1.6 * d[1]), (o[0] + 1.6 * d[0], o[1] + 1.6 * d[1]),
                  color="ink" if k == 0 else "muted", width=0.8 if k == 0 else 0.5, dash="solid" if k == 0 else "dashed")
        c.label((o[0] + 1.6 * d[0], o[1] + 1.6 * d[1]), names[k], pos=LINE + 120 * k, size="footnotesize")
    c.arc(o, 0.75, LINE + 8, LINE + 112, color="accent", width=0.6, arrow="->")
    c.label((o[0] + 0.75 * math.cos(math.radians(LINE + 90)), o[1] + 0.75 * math.sin(math.radians(LINE + 90))),
            "R", pos=LINE + 90, size="footnotesize", color="accent")
    c.label((o[0] + 1.75 * math.cos(math.radians(50)), o[1] + 1.75 * math.sin(math.radians(50))), "\\mathbb{R}^2",
            pos="center", size="footnotesize")

    for cx, turn, name, lab in ((6.6, 120, "\\mathbb{C}(1, -i)", "\\omega"),
                                (10.0, 240, "\\mathbb{C}(1, i)", "\\omega^2")):
        p = (cx, 0.0)
        c.circle(p, 1.2, color="ink", width=0.6)
        c.point(p, None, r=1.2)
        a0 = 10.0
        v = (cx + 0.95 * math.cos(math.radians(a0)), 0.95 * math.sin(math.radians(a0)))
        if turn == 120:
            w = (cx + 0.95 * math.cos(math.radians(a0 + 120)), 0.95 * math.sin(math.radians(a0 + 120)))
            c.arc(p, 0.55, a0 + 10, a0 + 110, color="accent", width=0.6, arrow="->")
            mid = a0 + 60
        else:
            w = (cx + 0.95 * math.cos(math.radians(a0 - 120)), 0.95 * math.sin(math.radians(a0 - 120)))
            c.arc(p, 0.55, a0 - 110, a0 - 10, color="accent", width=0.6, arrow="<-")
            mid = a0 - 60
        c.arrow(p, v, color="ink", width=0.6)
        c.arrow(p, w, color="ink", width=0.6)
        c.label((cx + 0.55 * math.cos(math.radians(mid)), 0.55 * math.sin(math.radians(mid))), lab, pos=mid,
                size="footnotesize", color="accent")
        c.label((cx, -1.95), name, pos="center", size="footnotesize")
    c.label((8.3, 0.0), "\\oplus", pos="center", size="footnotesize")
