"""G6, Chapter 9, fig:unfm-green-disc. Level curves of Green's functions for the values 0.1, 0.25, 0.5, 1 and 2.

(a) The unit disc with the pole 0: G = -log|z|, and the curves are the circles |z| = e^(-c).
(b) The annulus 1/4 < |z| < 1 with the pole 0.6. With s = -log|z| in (0, L), L = log 4, and z = e^(-s + i theta), Green's function is
the Fourier series G = a(L - b)/L + 2 sum_n sinh(na) sinh(n(L - b)) cos(n theta)/(n sinh(nL)), where a <= b are the values s and
s0 = -log 0.6 in order. The program sums the series through l(x) = -log|1 - e^(-x + i theta)| over the images of the pole. It
checks the sum against the series, the value 0 on both circles, that G is below Green's function of the disc, and that G rises
and then falls in s. The maximum over s falls when |theta| grows, and for theta = pi it is about 0.003, the value at the saddle
point. All five values are larger, so each level is one closed curve with |theta| < pi, which goes round the pole and not
round the hole. The program finds the largest |theta| of each curve and then the two values of s for each theta.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

L = math.log(4)
P = 0.6
S0 = -math.log(P)
LEVELS = [0.1, 0.25, 0.5, 1.0, 2.0]


def ell(x, t):
    return -0.5 * math.log(1 - 2 * math.exp(-x) * math.cos(t) + math.exp(-2 * x))


def green(s, t):
    a, b = min(s, S0), max(s, S0)
    v, d = a * (L - b) / L, b - a
    for j in range(25):
        k = 2 * j * L
        v += ell(d + k, t) - ell(d + 2 * a + k, t) - ell(d + 2 * (L - b) + k, t) + ell(2 * L - d + k, t)
    return v


def fourier(s, t, n=200):
    a, b = min(s, S0), max(s, S0)
    return a * (L - b) / L + 2 * sum(math.sinh(k * a) * math.sinh(k * (L - b)) * math.cos(k * t) / (k * math.sinh(k * L))
                                     for k in range(1, n))


for s, t in ((0.2, 1.0), (0.9, 2.5), (1.2, 0.3), (0.05, 3.1)):
    g = green(s, t)
    assert abs(g - fourier(s, t)) < 1e-9
    z = np.exp(-s + 1j * t)
    assert 0 < g < -math.log(abs((z - P) / (1 - P * z)))
assert max(abs(green(s, t)) for s in (1e-13, L - 1e-13) for t in (0.4, 2.0, 3.0)) < 1e-9


def top(t):
    """The s with the largest G(s, t), and the value. G rises and then falls in s, checked on a grid."""
    ss = np.linspace(0.002, L - 0.002, 160)
    v = [green(s, t) for s in ss]
    i = int(np.argmax(v))
    assert all(p < q for p, q in zip(v[:i], v[1:i + 1])) and all(p > q for p, q in zip(v[i:], v[i + 1:]))
    lo, hi = ss[max(i - 1, 0)], ss[min(i + 1, 159)]
    for _ in range(60):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (m1, hi) if green(m1, t) < green(m2, t) else (lo, m2)
    return (lo + hi) / 2, green((lo + hi) / 2, t)


def solve(c, t, lo, hi):
    """The s between lo (G < c) and hi (G > c) with G(s, t) = c."""
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if green(m, t) < c else (lo, m)
    return (lo + hi) / 2


TS = np.linspace(1e-4, math.pi, 121)
MAX = [top(t) for t in TS]
assert all(p[1] > q[1] for p, q in zip(MAX, MAX[1:]))
SADDLE = MAX[-1][1]
assert 0.0029 < SADDLE < 0.0031 < min(LEVELS)


def level(c):
    """The closed curve of the level c, as a list of (s, t)."""
    lo, hi = 1e-4, math.pi
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if top(m)[1] > c else (lo, m)
    ts = lo * np.sin(np.linspace(1e-3, math.pi / 2, 50))
    ms = [top(t)[0] for t in ts]
    low = [(solve(c, t, 0, m), t) for t, m in zip(ts, ms)]
    up = [(solve(c, t, L, m), t) for t, m in zip(ts, ms)]
    q = low + up[::-1]
    return q + [(s, -t) for s, t in q[::-1]]


CURVES = {c: level(c) for c in LEVELS}
assert all(max(t for _, t in CURVES[c]) < 0.8 * math.pi for c in LEVELS)

ALT = ("Two panels. (a) The unit disc with its centre marked and five circles round the centre. (b) A ring with a marked point to "
       "the right of the hole. Five closed curves go round the point, one inside the other. The two small ones are nearly circles. "
       "The large ones follow the outer circle on the right and have a dent on the side of the hole.")


@figure("g6-unfm-green-disc", size=(FULL * 0.95, 2.2), panels=2, alt=ALT)
def plot(a, b):
    for c in LEVELS:
        a.circle((0, 0), math.exp(-c), color="series1", width=0.8)
        b.path([(math.exp(-s) * math.cos(t), math.exp(-s) * math.sin(t)) for s, t in CURVES[c]], color="series1", width=0.8,
               closed=True)
    a.circle((0, 0), 1, color="ink", width=1.0)
    b.circle((0, 0), 1, color="ink", width=1.0)
    b.circle((0, 0), 0.25, color="ink", width=1.0)
    a.point((0, 0), r=1.6)
    b.point((P, 0), r=1.4)
