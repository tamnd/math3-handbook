"""N13, Chapter 12, fig:hkk-tubes. Two tubes of width 1/6 that cross at 40 degrees, and nine tubes through one point.

The program checks the area d^2 / sin 40 of the common part with the vertices of the parallelogram.
"""

import math

from mhb.figlib import FULL, figure

D, TH = 1 / 6, math.radians(40)


def tube(a):
    u, v = (math.cos(a) / 2, math.sin(a) / 2), (-math.sin(a) * D / 2, math.cos(a) * D / 2)
    return [(s * u[0] + t * v[0], s * u[1] + t * v[1]) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def corner(s, t):                   # the point with x.n1 = s d/2 and x.n2 = t d/2 for the normals of the two tubes
    a, b = -TH / 2, TH / 2
    n1, n2 = (-math.sin(a), math.cos(a)), (-math.sin(b), math.cos(b))
    det = n1[0] * n2[1] - n1[1] * n2[0]
    p, q = s * D / 2, t * D / 2
    return (p * n2[1] - q * n1[1]) / det, (n1[0] * q - n2[0] * p) / det


COMMON = [corner(-1, -1), corner(1, -1), corner(1, 1), corner(-1, 1)]
AREA = abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(COMMON, COMMON[1:] + COMMON[:1]))) / 2
assert abs(AREA - D * D / math.sin(TH)) < 1e-12 and abs(AREA - 0.0432) < 5e-5

ALT = ("Left: two long rectangles that cross at an angle of 40 degrees, with the common parallelogram dark. Right: nine long rectangles "
       "through one point, like the spokes of a wheel. They cover each other only near the center.")


@figure("n13-hkk-tubes", size=(FULL * 0.85, 2.0), panels=2, share=True, alt=ALT)
def tubes(left, right):
    for a in (-TH / 2, TH / 2):
        left.region(tube(a), color="accent", k=0.8)
        left.path(tube(a), color="accent", width=0.8, closed=True)
    left.path(COMMON, color="accent", width=0.8, closed=True, fill="accent!60")
    left.angle((0, 0), (math.cos(TH / 2), -math.sin(TH / 2)), (math.cos(TH / 2), math.sin(TH / 2)), label=r"\theta", r=36)
    left.brace(tube(TH / 2)[2], tube(TH / 2)[1], r"\delta", size="small")
    left.caption = r"$|T_j \cap T_k| = \delta^2 / \sin\theta$"
    for k in range(9):
        right.path(tube(math.pi * k / 9), color=None, closed=True, fill="accent", opacity=0.13)
    for k in range(9):
        right.path(tube(math.pi * k / 9), color="accent", width=0.6, closed=True)
    right.caption = "nine tubes through one point"
