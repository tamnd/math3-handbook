"""A5, Chapter 9, fig:quin-cos11. The quintic with roots 2 cos(2 pi k/11) and its cyclic group.

h = x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1. Left: its graph on [-2.05, 1.85] with the roots c_k = 2 cos(2 pi k/11),
k = 1..5. Right: the eleventh roots of unity zeta^k on the unit circle; zeta^k and zeta^-k are joined, since
c_k = zeta^k + zeta^-k. The map zeta -> zeta^2 moves the pairs 1 -> 2 -> 4 -> 3 -> 5
-> 1. The program checks that each c_k is a root of h and the cycle of the indices.
"""

import cmath
import math

from mhb.figlib import FULL, figure

H = [1, 1, -4, -3, 3, 1]


def h(x):
    return x ** 5 + x ** 4 - 4 * x ** 3 - 3 * x ** 2 + 3 * x + 1


C = {k: 2 * math.cos(2 * math.pi * k / 11) for k in range(1, 6)}
assert all(abs(h(c)) < 1e-12 for c in C.values())


def pair(k):
    k %= 11
    return min(k, 11 - k)


NEXT = {k: pair(2 * k) for k in range(1, 6)}
cyc, k = [1], NEXT[1]
while k != 1:
    cyc.append(k)
    k = NEXT[k]
assert cyc == [1, 2, 4, 3, 5]
LPOS = {1: "above left", 2: "above right", 3: "above left", 4: "above right", 5: "below right"}
Z = {k: cmath.exp(2j * math.pi * k / 11) for k in range(11)}

ALT = ("Two panels. Left: the graph of the quintic, which crosses the x-axis five times, at about minus 1.92, minus "
       "1.31, minus 0.28, 0.83 and 1.68, labelled c 5, c 4, c 3, c 2 and c 1. Right: eleven dots on the unit "
       "circle, the eleventh roots of unity, with 1 on the positive real axis. Dashed vertical lines join zeta to "
       "the k and zeta to the minus k for k = 1 to 5, labelled k. Below the circle: 1 to 2 to 4 to 3 to 5 to 1.")


@figure("a5-quin-cos11", size=(FULL, 2.5), panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def cos11(a, b):
    a.axes(-2.1, 1.9, -2.2, 2.2, xlabel="x", ylabel="y", xticks=(-1, 1), yticks=(-2, 2), zero="")
    a.function(h, -2.02, 1.82, n=400, ymax=2.2)
    for k, c in C.items():
        a.point((c, 0), "c_" + str(k), pos=LPOS[k], color="accent", r=2.2, lcolor="ink", size="scriptsize")
    a.caption = r"roots $c_k = 2\cos(2\pi k/11)$"

    b.view(-1.45, 1.45, -1.35, 1.35)
    b.circle((0, 0), 1.0, color="muted", width=0.5)
    b.segment((-1.3, 0), (1.3, 0), color="muted", width=0.4)
    for k, z in Z.items():
        b.point((z.real, z.imag), color="accent", r=2.0)
    for k in range(1, 6):
        z = Z[k]
        b.helper((z.real, z.imag), (z.real, -z.imag))
        b.label((z.real, z.imag), str(k), pos=math.degrees(cmath.phase(z)), size="scriptsize", gap=3)
    b.label((1.0, 0), "0", pos="below right", size="scriptsize")
    b.label((0, -1.25), r"1 \to 2 \to 4 \to 3 \to 5 \to 1", pos="center", size="footnotesize")
    b.caption = r"$\zeta \mapsto \zeta^2$ on the pairs"
