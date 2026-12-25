"""P4, Chapter 11, fig:bpth-lil. Simulated paths and the bound of the law of the iterated logarithm.

(a) 2^20 steps of length 1. (b) B(t)/sqrt(t) at log t = k/16 by exact Gaussian steps, divided by sqrt(2 log log t). The
program checks that the largest quotient over the blocks 2^j <= log t < 2^(j+1) is above 1 in some of them and below 1
in others.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import thin

N = 2 ** 20
A = np.concatenate([[0.0], np.cumsum(np.random.default_rng(5).standard_normal(N))])
T = np.arange(N + 1)


def psi(t):
    return np.sqrt(2 * t * np.log(np.log(t)))


assert abs(psi(1e6) - 2292) < 1 and np.abs(A).max() < psi(N) < 2400

STEP = 1 / 16
Z = np.random.default_rng(4).standard_normal(2 ** 21 + 1)
KEEP, SD = float(np.exp(-STEP / 2)), float(np.sqrt(-np.expm1(-STEP)))
X = [float(Z[0])]
for z in (SD * Z[1:]).tolist():
    X.append(KEEP * X[-1] + z)
LOG = np.arange(2 ** 21 + 1) * STEP
assert LOG[-1] == 2 ** 17
FROM = 8 * 16
Q = np.array(X)[FROM:] / np.sqrt(2 * np.log(LOG[FROM:]))
CLOCK = np.log2(LOG[FROM:])
TOPS = [float(Q[(CLOCK >= j) & (CLOCK < j + 1)].max()) for j in range(3, 17)]
assert [round(x, 2) for x in TOPS] == [1.17, 1.10, 0.53, 0.81, 0.94, 1.14, 1.06, 1.18, 0.99, 1.02, 0.87, 0.91, 0.96, 0.94]
assert -1.4 < Q.min() and Q.max() < 1.2

ALT = ("Two panels. In the first one a ragged path lies between two dashed curves that open to the right like a "
       "parabola, except near the left end. In the second one the quotient moves between -1.4 and 1.2 on a "
       "logarithmic clock. It passes the dashed levels 1 and -1 in some places, and to the right it fills a band "
       "between them.")


@figure("p4-bpth-lil", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def lil(a, b):
    a.axes(0, 1, -2.5, 2.5, xlabel="t/2^{20}", ylabel="B_t/1000", xticks=[0.5, 1], yticks=[-2, -1, 0, 1, 2], over=0.1,
           origin=(0, -2.5), zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    x = np.concatenate([np.linspace(16, 2 ** 14, 40), np.linspace(2 ** 14, N, 80)[1:]])
    for s in (1, -1):
        a.path([(round(float(t) / N, 5), round(float(s * psi(t)) / 1000, 5)) for t in x], color="ink", width=0.8,
               dash="dashed")
    a.curve(thin(T / N, A / 1000), color="series1", width=0.5)
    b.axes(3, 17, -1.6, 1.6, xlabel=r"\log_2 \log t", ylabel=r"B_t/\psi(t)", xticks=[4, 8, 12, 16], yticks=[-1, 0, 1], over=0.6,
           origin=(3, -1.6), zero="")
    b.path([(3, 0), (17, 0)], color="muted", width=0.3)
    b.curve(thin(CLOCK, Q, 480), color="series1", width=0.4)
    for y in (1, -1):
        b.path([(3, y), (17, y)], color="ink", width=0.8, dash="dashed")
