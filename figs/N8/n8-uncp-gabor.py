"""N8, Chapter 11, fig:uncp-gabor. Two atoms of Gabor's lattice and the boxes of the atoms.

g_(m,n)(t) = exp(2 pi i n t) g(t - m) with g(t) = 2^(1/4) exp(-pi t^2). The spreads of g and of its transform are
1/(2 sqrt pi) = 0.2821. The program checks the norm 1, the mean m and the spread of g_(m,n) by Simpson's rule, and in
the same way the mean n and the spread of the transform exp(-2 pi i m (xi - n)) g(xi - n).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def simpson(h, a, b, k):
    d = (b - a) / k
    return (h(a) + h(b) + sum((4 if j % 2 else 2) * h(a + j * d) for j in range(1, k))) * d / 3


def g(t):
    return 2 ** 0.25 * math.exp(-PI * t * t)


S = 1 / (2 * math.sqrt(PI))
ATOMS = ((0, 0), (2, 3))
for centre in (0, 2, 3):
    a, b = centre - 6, centre + 6
    assert abs(simpson(lambda t: g(t - centre) ** 2, a, b, 4000) - 1) < 1e-9
    mean = simpson(lambda t: t * g(t - centre) ** 2, a, b, 4000)
    var = simpson(lambda t: (t - mean) ** 2 * g(t - centre) ** 2, a, b, 4000)
    assert abs(mean - centre) < 1e-9 and abs(math.sqrt(var) - S) < 1e-9
assert round(S, 4) == 0.2821

ALT = ("Two panels. Left: the real part of g_{0,0}, a Gaussian with its centre at 0, and that of g_{2,3}, a wave of "
       "frequency 3 under a Gaussian with its centre at 2. Right: the plane of t and xi with squares of half-side "
       "0.2821 around the points (m, n) for m from -1 to 3 and n from 0 to 4. The squares at (0, 0) and (2, 3) are "
       "filled.")


@figure("n8-uncp-gabor", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1.35, 1), alt=ALT)
def gabor(left, right):
    left.axes(-1.4, 3.4, -1.35, 1.35, xlabel="t", ylabel="", xticks=[-1, 0, 1, 2, 3], yticks=[-1, 0, 1], over=0.2,
              origin=(-1.4, -1.35))
    left.segment((-1.4, 0), (3.4, 0), color="muted", width=0.4)
    left.function(g, -1.4, 1.4, n=200, color="accent", width=1.0)
    left.function(lambda t: g(t - 2) * math.cos(2 * PI * 3 * t), 0.6, 3.4, n=600, color="accent", width=1.0)
    left.label((0.25, g(0.25)), "g_{0,0}", pos="right", size="scriptsize", gap=3)
    left.label((2.3, 0.95), "g_{2,3}", pos="right", size="scriptsize", gap=2)
    right.axes(-1.5, 3.5, -0.5, 4.5, xlabel="t", ylabel=r"\xi", xticks=[-1, 0, 1, 2, 3], yticks=range(5), over=0.3,
               origin=(-1.5, -0.5))
    for m in range(-1, 4):
        for n in range(5):
            pts = [(m + s * S, n + t * S) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            if (m, n) in ATOMS:
                right.region(pts, color="accent")
            right.polygon(pts, color="accent" if (m, n) in ATOMS else "ink", width=1.0 if (m, n) in ATOMS else 0.6)
            right.point((m, n), color="accent" if (m, n) in ATOMS else "ink", r=0.9)
