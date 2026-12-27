"""P7, Chapter 5, fig:mzes-linearization. The mean score of 30 values from a Cauchy law with the center 0, as a function of
the center, and the line through its value at 0 with the slope -V = -1/2. The program finds the zeros of both.
"""

import numpy as np

from mhb.figlib import WIDE, figure

N = 30
X = np.random.default_rng(6).standard_cauchy(N)


def score(t):
    u = X - t
    return float(np.mean(2 * u / (1 + u * u)))


HEIGHT = score(0.0)
LINE_ZERO = 2 * HEIGHT
lo, hi = -1.0, 1.0
assert score(lo) > 0 > score(hi)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if score(mid) > 0 else (lo, mid)
ZERO = lo
assert abs(HEIGHT - 0.186) < 5e-4 and abs(LINE_ZERO - 0.371) < 1e-3 and 0.2 < ZERO < 0.3

GRID = [-3 + 0.05 * i for i in range(121)]
ALT = ("A curve falls from about 0.5 on the left through 0 near 0.28 to about -0.6 on the right. A straight line with the slope -1/2 "
       "meets the curve at the center 0 at the height 0.186 and has its own zero at 0.371, near the zero of the curve.")


@figure("p7-mzes-linearization", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def linearization(c):
    c.axes(-3, 3, -0.7, 0.7, xlabel="\\theta", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-0.5, 0.5], over=0.06, zero="")
    c.curve([(t, score(t)) for t in GRID])
    c.segment((-1, HEIGHT + 0.5), (1.7, HEIGHT - 0.85), color="ink", width=0.8)
    c.point((0, HEIGHT), r=1.6)
    c.point((ZERO, 0), color="accent", r=1.6)
    c.point((LINE_ZERO, 0), r=1.6)
    c.label((0, 0), "\\theta_0", pos="below left", size="footnotesize")
