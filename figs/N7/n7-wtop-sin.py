"""N7, Chapter 7, fig:wtop-sin. The functions sin(n x) on [0, 2 pi] and their integrals against g(x) = x.

The functions sin(n x)/sqrt(pi) are orthonormal in L^2[0, 2 pi], so the integrals of x sin(n x) tend to 0. An
integration by parts gives the value -2 pi/n. The left panel draws sin(n x) for n = 1, 4 and 16. The right panel draws
the integrals for n = 1 to 20. The program checks the value -2 pi/n by the midpoint rule and the norm sqrt(pi).
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 4, 16)
NMAX = 20
M = 20000
H = 2 * math.pi / M


def integral(f):
    return H * sum(f((j + 0.5) * H) for j in range(M))


for n in range(1, NMAX + 1):
    v = integral(lambda x: x * math.sin(n * x))
    assert abs(v + 2 * math.pi / n) < 1e-4
for n in NS:
    assert abs(integral(lambda x: math.sin(n * x) ** 2) - math.pi) < 1e-9

ALT = ("Two panels. Left: the graphs of sin(x), sin(4x) and sin(16x) on the interval from 0 to 2 pi; the more the "
       "function oscillates, the more its positive and negative parts cancel. Right: for n from 1 to 20, dots at the "
       "height -2 pi/n for the integral of x sin(nx) over the interval. The dots rise towards 0.")


@figure("n7-wtop-sin", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def sin_figure(left, right):
    tp = 2 * math.pi
    left.axes(0, tp + 0.3, -1.3, 1.25, xlabel="x", ylabel="", xticks=[math.pi, tp], yticks=[-1, 0, 1],
              xticklabels=[r"\pi", r"2\pi"], origin=(0, -1.3), over=0.1, zero="")
    left.segment((0, 0), (tp, 0), color="muted", width=0.4)
    for i, n in enumerate(NS):
        left.function(lambda x, n=n: math.sin(n * x), 0, tp, n=600, color=f"series{i + 1}",
                      width=1.0 if n == 1 else 0.6)
    left.label((math.pi / 2, 1), "n = 1", pos="above", size="scriptsize", color="series1", gap=2)
    left.caption = r"$\sin(n x)$ for $n = 1, 4, 16$"
    right.axes(0, NMAX + 0.8, -6.8, 0.6, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20],
               yticks=[-6, -4, -2, 0], origin=(0, -6.8), over=0.3, zero="")
    right.segment((0, 0), (NMAX + 0.8, 0), color="muted", width=0.5, dash="dashed")
    for n in range(1, NMAX + 1):
        right.point((n, -tp / n), r=1.4, color="series1")
    right.label((5, -tp / 5), r"-2\pi/n", pos="below right", size="scriptsize", color="series1", gap=3)
    right.caption = r"$\int_0^{2\pi} x \sin(n x) \, dx$"
