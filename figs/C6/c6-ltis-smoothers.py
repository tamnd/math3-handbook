"""C6, Chapter 1, fig:ltis-smoothers. A noisy record and the record after each of three smoothers.

The record is x[n] = cos(2 pi n / 100) + 0.4 w[n] for 0 <= n < 200, where w is the noise of examples/C6/lti with the
seed 1. The program checks the root mean square errors of ex:ltis-smoothers over 100 <= n < 400."""

import math

from mhb.figlib import FULL, figure

from _ltis import HANN, THIRD, Ax, noise, recursion

N = 400
S = [math.cos(2 * math.pi * n / 100) for n in range(N)]
X = [s + w for s, w in zip(S, noise(1, N, 0.4))]


def three(w):
    """The average with the weights w of the left neighbor, the middle and the right neighbor."""
    g = [0.0] + X + [0.0]
    return [w[0] * g[n] + w[1] * g[n + 1] + w[2] * g[n + 2] for n in range(N)]


def rms(y, d=0):
    return math.sqrt(sum((y[n] - S[n - d]) ** 2 for n in range(100, N - 1)) / (N - 101))


YS = [X, three(THIRD), three(HANN), recursion(0.9, 0.1, X)]
for y, d, want in ((YS[0], 0, 0.386), (YS[1], 0, 0.217), (YS[2], 0, 0.229), (YS[3], 0, 0.350), (YS[3], 8, 0.128)):
    assert abs(rms(y, d) - want) < 0.0025, (rms(y, d), want)

ALT = ("Four plots of 200 samples between -2 and 2, each with the same thin cosine of two periods. The record jumps "
       "around the cosine. The average of three neighbors and the average with the weights 1/4, 1/2, 1/4 follow the "
       "cosine with smaller jumps. The recursion gives an almost smooth curve that is lower than the cosine and "
       "moved to the right by about eight samples.")
CAPS = ["the record", "average of three", r"weights $\frac14, \frac12, \frac14$", "recursion"]


@figure("c6-ltis-smoothers", size=(FULL, 3.1), panels=4, cols=2, aspect="auto", share=False, alt=ALT)
def smoothers(cs):
    for c, y, cap in zip(cs, YS, CAPS):
        c.view(-0.25, 2.6, -0.08, 1.3)
        ax = Ax(c, (0, 200), (-2.1, 2.1), 2.3, 1.1, xticks=[(50, ""), (100, "100"), (150, ""), (200, "200")],
                yticks=[(-1, "-1"), (0, "0"), (1, "1")], xlabel="n")
        ax.curve(list(enumerate(y[:200])), color="accent", width=0.8)
        ax.curve(list(enumerate(S[:201])), color="ink", width=0.5)
        c.caption = cap
