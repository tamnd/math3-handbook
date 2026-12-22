"""C6, Chapter 6, fig:tfrq-frames. A tight frame of three vectors, and a frame with its dual.

Left: the unit vectors at 0, 120 and 240 degrees, a tight frame with A = 3/2. Right: (1, 0), (0, 1), (1, 1) with the
frame operator ((2, 1), (1, 2)) and the dual frame (2/3, -1/3), (-1/3, 2/3), (1/3, 1/3). The program checks both.
"""

from fractions import Fraction as Q
from math import cos, pi, sin

from mhb.figlib import FULL, figure

U = [(cos(t * pi / 180), sin(t * pi / 180)) for t in (0, 120, 240)]
for i in range(2):
    for j in range(2):
        assert abs(sum(u[i] * u[j] for u in U) - (1.5 if i == j else 0)) < 1e-12
V = [(1, 0), (0, 1), (1, 1)]
S = [[sum(v[i] * v[j] for v in V) for j in range(2)] for i in range(2)]
assert S == [[2, 1], [1, 2]]
DUAL = [(Q(2 * a - b, 3), Q(2 * b - a, 3)) for a, b in V]
assert DUAL == [(Q(2, 3), Q(-1, 3)), (Q(-1, 3), Q(2, 3)), (Q(1, 3), Q(1, 3))]

ALT = ("Left: three arrows of length 1 from the origin at angles of 120 degrees. Right: thin arrows from the origin to "
       "(1, 0), (0, 1) and (1, 1), and thick arrows to (2/3, -1/3), (-1/3, 2/3) and (1/3, 1/3).")
PLACE = ("right", "above left", "below left")


@figure("c6-tfrq-frames", size=(FULL * 0.9, 2.0), panels=2, share=False, alt=ALT)
def frames(left, right):
    left.circle((0, 0), 1, color="light", width=0.5)
    for j, u in enumerate(U):
        left.arrow((0, 0), u, color="accent", width=1.2)
        left.label(u, rf"\varphi_{j + 1}", pos=PLACE[j], size="footnotesize", gap=3)
    right.segment((-0.6, 0), (1.2, 0), color="light", width=0.5)
    right.segment((0, -0.6), (0, 1.2), color="light", width=0.5)
    for j, (v, d) in enumerate(zip(V, DUAL, strict=True)):
        e = (float(d[0]), float(d[1]))
        right.arrow((0, 0), v, color="ink", width=0.7)
        right.arrow((0, 0), e, color="accent", width=1.4)
        right.label(v, rf"\varphi_{j + 1}", pos=("below", "left", "above right")[j], size="footnotesize", gap=3)
        right.label(e, rf"\tilde\varphi_{j + 1}", pos=("below right", "left", "right")[j], color="accent",
                    size="footnotesize", gap=3)
