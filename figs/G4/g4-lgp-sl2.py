"""G4, Chapter 12, fig:lgp-sl2.

The image of exp in SL(2, R). (a) The trace of e^X against delta = -det X for X in sl(2, R), for delta from -100
to 3: 2 cos(sqrt(-delta)) for delta < 0 and 2 cosh(sqrt(delta)) for delta >= 0. The horizontal axis is squeezed by
the factor 12. The band of traces below -2 is shaded: no exponential has its trace there. The curve touches -2 at
delta = -pi^2 and -9 pi^2, where e^X = -I. (b) The hyperbola y = 1/x of the diagonal matrices diag(x, 1/x), for
|x| from 0.25 to 4. The branch x > 0 is drawn in colour: it is exp of the diagonal matrices of trace 0. On the
branch x < 0 only the point -I is an exponential, and the matrix g = diag(-2, -1/2) of prop:lgp-sl2-not-onto is
marked.

The program checks the trace formula against the exponential of random matrices of trace 0 (scaling, the series,
squaring), that the trace of g is -5/2, that diag(x, 1/x) for x > 0 is exp of diag(ln x, -ln x), and that
exp(pi (E - F)) = -I.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def expm(X, terms=40):
    k = max(0, int(math.ceil(math.log2(max(np.abs(X).sum(), 1e-12)))) + 1)
    Y = X / 2**k
    E, T = np.eye(len(X)), np.eye(len(X))
    for m in range(1, terms):
        T = T @ Y / m
        E = E + T
    for _ in range(k):
        E = E @ E
    return E


def trace_of_exp(d):
    return 2 * math.cos(math.sqrt(-d)) if d < 0 else 2 * math.cosh(math.sqrt(d))


rng = np.random.default_rng(12)
for _ in range(20):
    a, b, c = rng.normal(scale=2.0, size=3)
    X = np.array([[a, b], [c, -a]])
    assert abs(np.trace(expm(X)) - trace_of_exp(-np.linalg.det(X))) < 1e-9 * max(1, abs(np.trace(expm(X))))
    assert np.trace(expm(X)) >= -2 - 1e-9
G = np.diag([-2.0, -0.5])
assert abs(np.linalg.det(G) - 1) < 1e-15 and np.trace(G) == -2.5
for x in (0.3, 1.0, 3.5):
    assert np.allclose(expm(np.diag([math.log(x), -math.log(x)])), np.diag([x, 1 / x]))
assert np.allclose(expm(math.pi * np.array([[0.0, 1.0], [-1.0, 0.0]])), -np.eye(2), atol=1e-12)
SQ = 12.0
DS = np.linspace(-100, 3, 1200)
TR = [(d / SQ, trace_of_exp(d)) for d in DS]
ALT = ("Two panels. On the left, a wave that runs between heights -2 and 2 and turns upward at the right end, "
       "drawn over a shaded band below the height -2 that it never enters. On the right, the two branches of a "
       "hyperbola: the branch in the upper right in colour, the branch in the lower left grey, with two marked "
       "points on it.")


@figure("g4-lgp-sl2", size=(FULL, 2.3), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def sl2(a, b):
    a.view(-8.9, 0.75, -3.4, 4.4)
    a.path([(-8.6, -2), (0.5, -2), (0.5, -3.3), (-8.6, -3.3)], color=None, closed=True, fill="series2!18")
    a.path([(-8.6, -2), (0.5, -2)], color="series2", width=0.5, dash="dashed")
    a.arrow((-8.6, 0), (0.6, 0), color="muted", width=0.5)
    a.arrow((0, -3.3), (0, 4.3), color="muted", width=0.5)
    a.path(TR, color="series1", width=0.9)
    for k in (1, 3):
        a.point((-(k * math.pi) ** 2 / SQ, -2), r=1.4, color="series1")
    a.label((0.6, 0), r"\delta", pos="below", color="muted", size="footnotesize")
    a.label((0, 4.3), r"\operatorname{tr} e^X", pos="left", color="muted", size="footnotesize")
    a.label((0, 2), "2", pos="right", size="footnotesize")
    a.label((-8.6, -2), "-2", pos="left", size="footnotesize")
    a.label((-(math.pi) ** 2 / SQ, -2), r"-\pi^2", pos="below", color="series1", size="footnotesize")
    b.view(-4.4, 4.4, -4.4, 4.4)
    b.arrow((-4.3, 0), (4.3, 0), color="muted", width=0.5)
    b.arrow((0, -4.3), (0, 4.3), color="muted", width=0.5)
    xs = np.linspace(0.25, 4, 200)
    b.path([(x, 1 / x) for x in xs], color="series1", width=0.9)
    b.path([(-x, -1 / x) for x in xs], color="muted", width=0.9)
    b.point((1, 1), r=1.4, color="series1", label="I", pos="above right", size="footnotesize")
    b.point((-1, -1), r=1.6, color="ink", label="-I", pos="below left", size="footnotesize")
    b.point((-2, -0.5), r=1.6, color="series2", label="g", pos="below", size="footnotesize")
    b.label((3.0, 1 / 3.0), r"\exp", pos="above right", color="series1", size="footnotesize")
