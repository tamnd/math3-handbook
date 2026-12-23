"""N12, Chapter 8, fig:essp-bands. The two bands of a Jacobi operator of period two.

(H u)(n) = u(n + 1) + u(n - 1) + v(n) u(n) with v = (a, -a) of period 2. (a) For a = 1, the eigenvalues
+-(a^2 + 2 + 2 cos theta)^(1/2) of H(theta) = [[a, 1 + e^(-i theta)], [1 + e^(i theta), -a]] against theta, and the
bands [-sqrt 5, -1] and [1, sqrt 5] they sweep out. (b) The bands [-sqrt(a^2 + 4), -a] and [a, sqrt(a^2 + 4)]
against a in [0, 3], shaded. The program checks the eigenvalues of H(theta) against the formula, the discriminant
E^2 - a^2 - 2 against the trace of the product of the two transfer matrices, and the bands against the eigenvalues
of H on a long cycle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def hmat(a, t):
    w = 1 + np.exp(1j * t)
    return np.array([[a, np.conj(w)], [w, -a]])


def eig(a, t):
    return math.sqrt(a * a + 2 + 2 * math.cos(t))


for a in (0.0, 0.5, 1.0, 2.5):
    for t in np.linspace(0, 2 * math.pi, 13):
        ev = np.linalg.eigvalsh(hmat(a, t))
        assert np.allclose(ev, [-eig(a, t), eig(a, t)], atol=1e-12)
    for e in (-3.0, -0.4, 0.7, 2.2):
        m0 = np.array([[e - a, -1.0], [1.0, 0.0]])
        m1 = np.array([[e + a, -1.0], [1.0, 0.0]])
        assert abs(np.trace(m1 @ m0) - (e * e - a * a - 2)) < 1e-12

N = 400
for a in (0.5, 1.0):
    v = np.array([a if n % 2 == 0 else -a for n in range(N)])
    cyc = np.diag(v) + np.eye(N, k=1) + np.eye(N, k=-1)
    cyc[0, N - 1] = cyc[N - 1, 0] = 1.0
    ev = np.linalg.eigvalsh(cyc)
    assert abs(ev.min() + math.sqrt(a * a + 4)) < 1e-12 and abs(ev.max() - math.sqrt(a * a + 4)) < 1e-12
    assert np.min(np.abs(ev)) >= a - 1e-12 and np.min(np.abs(ev)) < a + 1e-3

ALT = ("Two panels. Left: against theta from 0 to 2 pi, an upper curve from sqrt 5 down to 1 at theta = pi and "
       "back, and its mirror image below 0; two thick bars on the vertical axis, from 1 to sqrt 5 and from -sqrt 5 "
       "to -1, with light strips across. Right: against a from 0 to 3, two shaded bands, the upper one between "
       "the line a and the curve sqrt(a^2 + 4), the lower one its mirror image, with the gap between them "
       "opening from 0.")


@figure("n12-essp-bands", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def bands(a, b):
    tp = 2 * math.pi
    s5 = math.sqrt(5)
    a.axes(0, tp + 0.5, -2.6, 2.6, xlabel="\\theta", ylabel="E", xticks=[math.pi, tp], xticklabels=["\\pi", "2\\pi"],
           yticks=[-2, -1, 1, 2], halo=("y-1", "y1"))
    for lo, hi in ((1, s5), (-s5, -1)):
        a.region([(0, lo), (tp, lo), (tp, hi), (0, hi)], color="series1", k=0.9)
        a.segment((0, lo), (0, hi), color="series1", width=2.6)
    a.function(lambda t: eig(1.0, t), 0, tp, n=200, color="series2")
    a.function(lambda t: -eig(1.0, t), 0, tp, n=200, color="series3")
    b.axes(0, 3, -4, 4, xlabel="a", ylabel="E", xticks=[1, 2, 3], yticks=[-4, -2, 2, 4])
    xs = np.linspace(0, 3, 121)
    up = [(float(x), float(x)) for x in xs] + [(float(x), math.sqrt(x * x + 4)) for x in xs[::-1]]
    b.region(up, color="series1", k=0.7)
    b.region([(x, -y) for x, y in up], color="series1", k=0.7)
    b.function(lambda x: math.sqrt(x * x + 4), 0, 3, n=100, color="series1", width=0.6)
    b.function(lambda x: -math.sqrt(x * x + 4), 0, 3, n=100, color="series1", width=0.6)
    b.segment((0, 0), (3, 3), color="series1", width=0.6)
    b.segment((0, 0), (3, -3), color="series1", width=0.6)
    b.label((2.4, 1.2), "\\text{gap}", pos="center", size="scriptsize", halo=True)
    a.caption = r"$\sigma(H(\theta))$ for $a = 1$"
    b.caption = r"$\sigma(H)$ against $a$"
