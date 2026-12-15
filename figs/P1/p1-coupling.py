"""P1, Chapter 12, fig:coupling. Two copies of the weather chain, from sunny and from rainy, run until they meet.

Panel (a): the copies move independently until the first time T at which they are in the same state, and together
after it, as in the proof of thm:markov-convergence. The draws are from numpy's default generator with the seed 2028;
here T = 6. Panel (b), on a log scale: the tail P(T > n) of the meeting time (dots) and the total variation distance
between the laws after n steps from sunny and from rainy (circles), for n = 0 to 20. The coupling inequality says
the circles lie below the dots. The program computes P(T > n) exactly from the chain of pairs (x, y) with x != y,
whose matrix Q has the entries P(x, x') P(y, y'), solves (I - Q) k = 1 for the mean meeting times, and checks the
values the text quotes: E[T] = 3.572, P(T > 5) = 0.1886, the distances 0.5, 0.24 and 0.0121 at n = 1, 2 and 6, and
the inequality at every n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

P = np.array([[0.7, 0.2, 0.1], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]])
CUM = np.cumsum(P, axis=1)
LEN = 14
RNG = np.random.default_rng(2028)
X, Y = [0], [2]
for _ in range(LEN):
    a = int(np.searchsorted(CUM[X[-1]], RNG.random(), side="right"))
    b = a if X[-1] == Y[-1] else int(np.searchsorted(CUM[Y[-1]], RNG.random(), side="right"))
    X.append(a)
    Y.append(b)
T = next(n for n in range(LEN + 1) if X[n] == Y[n])
assert T == 6 and X[T:] == Y[T:]

OFF = [(i, j) for i in range(3) for j in range(3) if i != j]
Q = np.array([[P[i, k] * P[j, m] for (k, m) in OFF] for (i, j) in OFF])
v = np.array([1.0 if p == (0, 2) else 0.0 for p in OFF])
NMAX = 20
TAIL, TV = [], []
Pn = np.eye(3)
for n in range(NMAX + 1):
    TAIL.append(v.sum())
    TV.append(0.5 * np.abs(Pn[0] - Pn[2]).sum())
    v, Pn = v @ Q, Pn @ P
ET = np.linalg.solve(np.eye(len(OFF)) - Q, np.ones(len(OFF)))[OFF.index((0, 2))]
assert round(ET, 3) == 3.572 and round(TAIL[5], 4) == 0.1886
assert np.allclose([TV[1], TV[2]], [0.5, 0.24]) and round(TV[6], 4) == 0.0121
assert all(d <= t + 1e-15 for d, t in zip(TV, TAIL, strict=True))
LEV = {0: 2, 1: 1, 2: 0}
NAMES = ["sunny", "cloudy", "rainy"]
ALT = ("Two panels. (a) Two step lines over 15 days, one starting at sunny and one at rainy, that move between three "
       "levels and meet at day 6, after which they are one line. (b) On a log scale, a row of dots and a row of "
       "circles both falling along straight lines from 1; the circles fall faster and stay below the dots.")


def steps(seq, off, last=False):
    """The step line of the states in seq from time 0; the last state gets its day too when last is True."""
    pts = []
    for n, s in enumerate(seq):
        pts += [(n, LEV[s] + off), (n + 1, LEV[s] + off)]
    return pts if last else pts[:-1]


@figure("p1-coupling", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1.2, 1), alt=ALT)
def coupling(a, b):
    a.axes(0, LEN + 1.5, -0.5, 2.6, xlabel="n", ylabel="", xticks=[0, T, 10, LEN + 1], yticks=[], origin=(0, -0.5),
           zero="", over=0.0)
    for s, y in LEV.items():
        a.segment((0, y), (LEN + 1, y), color="light", width=style.GRID)
        a.text((-0.4, y), NAMES[s], pos="left", size="footnotesize")
    a.path(steps(X[:T + 1], 0.07), color="series1", width=style.VECTOR)
    a.path(steps(Y[:T + 1], -0.07), color="series2", width=style.VECTOR)
    a.path([(p[0] + T, p[1]) for p in steps(X[T:], 0.0, last=True)], color="ink", width=style.VECTOR)
    a.segment((T, -0.5), (T, 2.3), color="muted", width=style.CONSTR, dash="dashed")
    a.label((T, 2.3), "T", pos="above", size="footnotesize")
    a.caption = "two copies meet"
    lo = -5
    b.axes(0, NMAX + 0.8, lo, 0.3, xlabel="n", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[],
           origin=(0, lo), zero="", over=0.0)
    for k in range(lo + 1, 1):
        b.segment((0, k), (NMAX, k), color="light", width=style.GRID)
        b.label((0, k), rf"10^{{{k}}}" if k else "1", pos="left", size="footnotesize")
    for n in range(NMAX + 1):
        b.point((n, math.log10(TAIL[n])), color="series1", r=1.5)
        if TV[n] > 10 ** lo:
            b.point((n, math.log10(TV[n])), color="series2", r=1.5, hollow=True)
    b.label((12, math.log10(TAIL[12])), r"P(T > n)", pos="above right", color="series1", size="footnotesize")
    b.label((7, math.log10(TV[7])), r"d_n", pos="below left", color="series2", size="footnotesize")
    b.caption = r"$P(T > n)$ and $d_n$"
