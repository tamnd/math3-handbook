"""N2, Chapter 9, fig:lag-rayleigh.

The quadratic form Q(x) = x . Ax of A = [[5, 2], [2, 2]] on the unit circle, the unit sphere of R^2. (a) The level
curves Q = 6 and Q = 1 are ellipses; Q = 6 touches the circle from outside at +-v1 = +-(2, 1)/sqrt 5, and Q = 1 from
inside at +-v2 = +-(1, -2)/sqrt 5. These are the eigenvectors of A, with the eigenvalues 6 and 1. (b) The values
Q(cos t, sin t) = 7/2 + (3/2) cos 2t + 2 sin 2t, between 1 and 6.

The method: the program computes the eigenvalues and eigenvectors with numpy, checks them against 6, 1 and v1, v2,
draws the ellipse Q = k as sqrt(k) (cos s v1/sqrt 6 + sin s v2) and checks Q on it, and checks that the largest and
smallest Q over 3600 points of the circle are 6 and 1.
"""

import math

import numpy as np

from mhb.figlib import figure

A = np.array([[5.0, 2.0], [2.0, 2.0]])
w, V = np.linalg.eigh(A)
assert np.allclose(w, [1, 6])
V1 = np.array([2.0, 1.0]) / math.sqrt(5)
V2 = np.array([1.0, -2.0]) / math.sqrt(5)
assert np.allclose(A @ V1, 6 * V1) and np.allclose(A @ V2, V2)


def Q(p):
    p = np.asarray(p)
    return p @ A @ p


def ellipse(k):
    s = np.linspace(0, 2 * math.pi, 181)
    pts = [math.sqrt(k) * (math.cos(t) * V1 / math.sqrt(6) + math.sin(t) * V2) for t in s]
    assert all(abs(Q(p) - k) < 1e-9 for p in pts)
    return pts


T = np.linspace(0, 2 * math.pi, 3601)
QT = [Q((math.cos(t), math.sin(t))) for t in T]
assert abs(max(QT) - 6) < 1e-5 and abs(min(QT) - 1) < 1e-5
assert all(abs(q - (3.5 + 1.5 * math.cos(2 * t) + 2 * math.sin(2 * t))) < 1e-9 for q, t in zip(QT, T))
ALT = ("Two panels. On the left, the unit circle with two ellipses: a long thin one, Q = 1, inside the circle "
       "touching it at two opposite points v2 and -v2, and a larger one of the same shape, Q = 6, outside the circle "
       "touching it at v1 and -v1, at a right angle to v2. On the right, the graph of Q(cos t, sin t) for t from 0 "
       "to 2 pi, a wave between 1 and 6 with two maxima and two minima.")


@figure("n2-rayleigh-sphere", size=(4.6, 2.2), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def rayleigh(a, b):
    b.aspect = "auto"
    a.view(-2.6, 2.6, -2.6, 2.6)
    a.arrow((-2.5, 0), (2.5, 0), color="muted", width=0.5)
    a.arrow((0, -2.5), (0, 2.5), color="muted", width=0.5)
    a.path(ellipse(6), color="accent", width=0.9, closed=True)
    a.path(ellipse(1), color="ink", width=0.9, closed=True, dash="dashed")
    a.circle((0, 0), 1.0, color="ink", width=1.2)
    for v, lab, pos in [(V1, r"\mathbf{v}_1", "above right"), (-V1, r"-\mathbf{v}_1", "below left"),
                        (V2, r"\mathbf{v}_2", "below right"), (-V2, r"-\mathbf{v}_2", "above left")]:
        a.point(v, color="accent" if lab.endswith("1}") else "ink")
        a.label(v, lab, pos=pos, size="small")
    a.label(math.sqrt(6) * V2, "Q = 6", pos="below right", color="accent", size="small")
    b.axes(0, 2 * math.pi, 0, 6.5, xlabel="t", ylabel="", xticks=[0, math.pi, 2 * math.pi],
           xticklabels=["0", r"\pi", r"2\pi"], yticks=[1, 6])
    b.function(lambda t: Q((math.cos(t), math.sin(t))), 0, 2 * math.pi, n=240, color="accent", width=1.2)
    for y in (1, 6):
        b.segment((0, y), (2 * math.pi, y), color="muted", width=0.4, dash="dashed")
    a.caption = "level curves of $Q$"
    b.caption = r"$Q(\cos t, \sin t)$"
