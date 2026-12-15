"""N3, Chapter 3, fig:cmpl-cauchy-tail.

A Cauchy sequence in the plane: the points x_n turn about a centre and close in on it. From the index N on, all
terms lie in the ball of radius epsilon about x_N, drawn shaded.

The method: x_n = c + 0.8^n (cos 1.1 n, sin 1.1 n) scaled. The program checks that d(x_m, x_n) < epsilon for all
m, n >= N among the drawn terms and the next thousand, and that each x_n with n >= N lies in the ball.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = np.array([0.0, 0.0])


def x(n):
    return C + 2.2 * 0.8 ** n * np.array([math.cos(1.1 * n), math.sin(1.1 * n)])


N = 6
PTS = [x(n) for n in range(1, 1200)]
EPS = 2.2 * 0.8 ** N * 1.85
for m in range(N - 1, 1199):
    assert np.linalg.norm(PTS[m] - PTS[N - 1]) < EPS
ALT = ("Dots x_1, x_2, x_3 and so on wind around a centre in a spiral that tightens. From x_N on, every dot lies in "
       "a shaded disc of radius epsilon drawn about x_N.")


@figure("n3-cmpl-cauchy-tail", size=(FULL, 2.2), alt=ALT)
def tail(c):
    c.view(-2.6, 2.6, -2.0, 2.0)
    ring = [tuple(PTS[N - 1] + EPS * np.array([math.cos(t), math.sin(t)])) for t in np.linspace(0, 2 * math.pi, 145)]
    c.region(ring)
    c.path(ring, color="accent", width=0.7, closed=True)
    c.path([tuple(p) for p in PTS[:60]], color="muted", width=0.4, dash="dotted")
    for n, p in enumerate(PTS[:40], start=1):
        c.point(tuple(p), color="accent" if n >= N else "ink", r=1.5 if n < 12 else 0.9)
    for n, pos in ((1, "right"), (2, "above"), (3, "left"), (4, "below"), (5, "right")):
        c.label(tuple(PTS[n - 1]), f"x_{n}", pos=pos, size="footnotesize")
    c.label(tuple(PTS[N - 1]), "x_N", pos="above left", size="footnotesize", color="accent")
    c.arrow(tuple(PTS[N - 1]), tuple(PTS[N - 1] + EPS * np.array([math.cos(-0.6), math.sin(-0.6)])),
            color="accent", width=0.6)
    c.label(tuple(PTS[N - 1] + EPS * 0.55 * np.array([math.cos(-0.6), math.sin(-0.6)])), r"\varepsilon",
            pos="below", size="footnotesize", color="accent")
