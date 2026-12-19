"""A4, Chapter 4, fig:ufd-euclid-gaussian. The Euclidean algorithm for 11 + 3i and 1 + 8i in the plane.

The remainders are 11 + 3i, 1 + 8i, 2 - 4i and -1 + 2i, and the next one is 0. The circles through them have the
radii sqrt(130), sqrt(65), sqrt(20) and sqrt(5). The program runs the algorithm with the rounding of
alg:ufd-gaussian-divmod and checks the remainders and the norms.
"""

import math

from mhb.figlib import WIDE, figure, style


def nearest(x, n):
    return math.floor((2 * x + n) / (2 * n))


def divmod_g(a, b):
    n = int((b * b.conjugate()).real)
    x = a * b.conjugate()
    q = complex(nearest(int(x.real), n), nearest(int(x.imag), n))
    return q, a - q * b


SEQ = [complex(11, 3), complex(1, 8)]
while SEQ[-1] != 0:
    SEQ.append(divmod_g(SEQ[-2], SEQ[-1])[1])
assert SEQ == [complex(11, 3), complex(1, 8), complex(2, -4), complex(-1, 2), 0]
NORMS = [int(abs(z) ** 2 + 0.5) for z in SEQ[:-1]]
assert NORMS == [130, 65, 20, 5]

ALT = ("Four points in the plane: 11 + 3i, 1 + 8i, 2 - 4i and -1 + 2i, joined in this order by arrows. Each point "
       "lies on a circle around the origin, of radius root 130, root 65, root 20 and root 5, and the circles shrink "
       "from one step to the next.")


@figure("a4-ufd-euclid-gaussian", size=(WIDE, 3.2), alt=ALT)
def euclid(c):
    R = math.sqrt(130)
    c.path([(-R - 0.5, 0), (R + 1.0, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -R - 0.5), (0, R + 1.0)], color="muted", width=style.AXIS, arrow="->")
    pts = [(z.real, z.imag) for z in SEQ[:-1]]
    for (x, y), n in zip(pts, NORMS):
        c.circle((0, 0), math.sqrt(n), color="muted", width=style.CTRL, dash="dashed")
    for p, q in zip(pts, pts[1:]):
        c.arrow(p, q, color="accent", width=style.CTRL)
    names = ["11 + 3i", "1 + 8i", "2 - 4i", "-1 + 2i"]
    poss = ["right", "above right", "below right", "above left"]
    for p, name, pos in zip(pts, names, poss):
        c.point(p, r=2.2, color="accent")
        c.label(p, name, pos=pos, color="accent", gap=3.8, halo=name == "-1 + 2i")
