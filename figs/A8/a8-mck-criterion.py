"""A8, Chapter 6, fig:mck-criterion. The linear characters of C_5 on the unit circle and the reflection of D_5.

The program places lambda_k at zeta^k with zeta = exp(2 pi i / 5). It builds D_5 as the pairs (e, k) acting on Z/5 by
x -> (-1)^e x + k, with r = (0, 1) and s = (1, 0), and computes the conjugate character
s.lambda_k (r^j) = lambda_k (s^-1 r^j s) directly. It checks that this is lambda_{-k}, the complex conjugate, so that
the orbits of s are {0}, {1, 4} and {2, 3}. It checks the degree count 1 + 1 + 2^2 + 2^2 = 10 = |D_5| of the two
linear characters from lambda_0 and the two induced characters of degree 2.
"""

import cmath
import math

from mhb.figlib import figure

N = 5
ZETA = cmath.exp(2j * math.pi / N)
D = [(e, k) for e in (0, 1) for k in range(N)]


def mul(g, h):
    e = (g[0] + h[0]) % 2
    return (e, ((-1) ** g[0] * h[1] + g[1]) % N)


def inv(g):
    return next(h for h in D if mul(g, h) == (0, 0))


R, S = (0, 1), (1, 0)
for k in range(N):
    for j in range(N):
        rj = (0, j)
        x = mul(mul(inv(S), rj), S)
        assert x[0] == 0
        val = ZETA ** (k * x[1])
        assert abs(val - ZETA ** ((-k) % N * j)) < 1e-12 and abs(val - (ZETA ** (k * j)).conjugate()) < 1e-12
ORBITS = sorted({tuple(sorted({k, (-k) % N})) for k in range(N)})
assert ORBITS == [(0,), (1, 4), (2, 3)]
assert 2 * 1 + 2 * 2 ** 2 == len(D)

ALT = ("A unit circle with five points zeta^k, k = 0 to 4, labeled lambda 0 to lambda 4, and the real axis. Dashed "
       "vertical segments join lambda 1 to lambda 4 and lambda 2 to lambda 3, its mirror images under the reflection "
       "s. The point lambda 0 lies on the real axis and is fixed.")


@figure("a8-mck-criterion", size=(3.6, 2.6), alt=ALT)
def criterion(c):
    r = 2.6
    c.segment((-r - 0.8, 0), (r + 0.8, 0), color="muted", width=0.5)
    c.circle((0, 0), r, color="muted", width=0.5)
    pts = [(r * (ZETA ** k).real, r * (ZETA ** k).imag) for k in range(N)]
    cols = {0: "ink", 1: "series1", 4: "series1", 2: "series2", 3: "series2"}
    for a, b in ((1, 4), (2, 3)):
        c.segment(pts[a], pts[b], color=cols[a], width=0.8, dash="dashed")
    places = {0: "above right", 1: "above right", 2: "above left", 3: "below left", 4: "below right"}
    for k, p in enumerate(pts):
        c.point(p, r=2.0, color=cols[k])
        c.label(p, r"\lambda_%d" % k, pos=places[k], size="footnotesize", color=cols[k])
    c.label((r + 0.8, 0), r"\mathbb{R}", pos="right", size="footnotesize", color="muted")
