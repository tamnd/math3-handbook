"""G6, Chapter 2, fig:brc-monodromy. The standard loops for y^2 = x^5 - 1 in the plane of x.

The branch values are the fifth roots of unity b_k = e^(2 pi i (k - 1)/5) and infinity. The loop gamma_k runs from 0
out to the circle of radius 0.22 round b_k on one side of the ray to b_k, round that circle counterclockwise, and
back on the other side. gamma_6 runs out to the circle |x| = 1.55 along the ray at angle -36 degrees, between b_5 and
b_1, round it clockwise (counterclockwise as seen from infinity), and back. The program checks that the small circles
are disjoint and miss the other branch values, and that the ray of gamma_6 misses them.
"""

import cmath
import math

from mhb.figlib import FULL, figure

B = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
R, D, BIG = 0.22, 0.05, 1.55
assert min(abs(B[i] - B[j]) for i in range(5) for j in range(i)) > 2 * R + 0.5
RAY = cmath.exp(-1j * math.pi / 5)
Y0 = -1                                               # the label of y_0 sits in the free sector between b_3 and b_4
assert min(abs(b - max(0, b.real * RAY.real + b.imag * RAY.imag) * RAY) for b in B) > 0.5   # from b to the ray


def keyhole(b):
    """The points of gamma: from 0 out on the right of the ray to b, once round b counterclockwise, and back on the
    left to 0."""
    a = cmath.phase(b)
    n = cmath.exp(1j * (a + math.pi / 2))
    phi = math.asin(D / R)
    out = [0, 0.2 * b - D * n, b + R * cmath.exp(1j * (a + math.pi + phi))]
    arc = [b + R * cmath.exp(1j * (a + math.pi + phi + (2 * math.pi - 2 * phi) * s / 60)) for s in range(61)]
    back = [0.2 * b + D * n, 0]
    return [(z.real, z.imag) for z in out + arc + back]


ALT = ("Five dots on a dashed unit circle, the fifth roots of unity, and the basepoint at the centre. From the centre a "
       "keyhole shaped loop runs out to each dot, round it counterclockwise and back; the loops are labelled gamma 1 "
       "to gamma 5. A large circle round all of them, reached along a ray from the centre, is run clockwise and "
       "labelled gamma 6.")


@figure("g6-brc-monodromy", size=(FULL * 0.62, 2.6), alt=ALT)
def plot(ax):
    ax.circle((0, 0), 1, color="muted", width=0.5, dash="dashed")
    for k, b in enumerate(B):
        ax.path(keyhole(b), color="accent", width=0.9)
        a = math.degrees(cmath.phase(b))
        ax.arc((b.real, b.imag), R, a - 25, a + 25, n=12, color="accent", width=0.9, arrow="->")
        ax.point((b.real, b.imag), r=1.8)
        lab = b * (1 + R + 0.17)
        ax.label((lab.real, lab.imag), rf"\gamma_{k + 1}", pos="center", size="footnotesize")
    ax.segment((0, 0), (BIG * RAY.real, BIG * RAY.imag), color="ink", width=0.7)
    a = math.degrees(cmath.phase(RAY))
    ax.arc((0, 0), BIG, a, a + 359.5, n=200, color="ink", width=0.7)
    ax.arc((0, 0), BIG, 80, 95, n=12, color="ink", width=0.7, arrow="<-")
    ax.label((0, BIG), r"\gamma_6", pos="above", size="footnotesize")
    ax.point((0, 0), r=1.8)
    ax.label((0.3 * Y0, 0), "y_0", pos="center", size="footnotesize")
