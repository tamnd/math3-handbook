"""P3, Chapter 12, fig:mkv-strong-markov. The walk after a stopping time starts afresh.

The walk has steps +1 with the probability 0.6 and -1 with the probability 0.4, and tau is its first visit to 3.
Panel (a) draws one path from numpy seed 13 up to tau + 20: the part before tau in grey and the part after it in
colour, with the level 3 dashed. Panel (b) runs 10000 walks of 400 steps and plots the frequencies of
X_{tau+20} - X_tau against the law of S_20 = 2B - 20 with B binomial(20, 0.6). The program checks that each walk
reaches 3 by step 380 and that each frequency is within 0.015 of its probability. It prints tau of the
path and the means of tau and of the gain.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P, LEVEL, AFTER, RUNS, STEPS = 0.6, 3, 20, 10000, 400
rng = np.random.default_rng(13)


def walk(n):
    return np.concatenate([[0], np.cumsum(np.where(rng.random(n) < P, 1, -1))])


PATH = walk(200)
TAU = int(np.argmax(PATH == LEVEL))
assert PATH[TAU] == LEVEL and TAU + AFTER <= 200

W = np.concatenate([np.zeros((RUNS, 1), dtype=int),
                    np.cumsum(np.where(rng.random((RUNS, STEPS)) < P, 1, -1), axis=1)], axis=1)
HIT = W == LEVEL
assert HIT.any(axis=1).all()
T = HIT.argmax(axis=1)
assert T.max() + AFTER <= STEPS
ROWS = np.arange(RUNS)
D = W[ROWS, T + AFTER] - W[ROWS, T]
VALS = np.arange(-AFTER, AFTER + 1, 2)
FREQ = np.array([(D == v).mean() for v in VALS])
PMF = np.array([math.comb(AFTER, (v + AFTER) // 2) * P ** ((v + AFTER) // 2) * (1 - P) ** ((AFTER - v) // 2)
                for v in VALS])
assert np.abs(FREQ - PMF).max() < 0.015

if __name__ == "__main__":
    print(f"tau of the path {TAU}; mean tau {T.mean():.4f} (exact 15); mean gain {D.mean():.4f} (exact 4)")

ALT = ("Two panels. (a) A random walk path in grey that wanders and first touches a dashed line at height 3 at a "
       "marked time tau; from there the path continues in colour for 20 more steps. (b) A histogram of the gain "
       "in the 20 steps after tau, a hump centred near 4, with dots at the binomial probabilities on top of the bars.")


@figure("p3-mkv-strong-markov", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def strong_markov(a, b):
    end = TAU + AFTER
    lo, hi = int(PATH[:end + 1].min()) - 1, int(PATH[:end + 1].max()) + 1
    a.axes(0, end + 1, lo, hi, xlabel="n", ylabel="X_n", xticks=[TAU], xticklabels=[r"\tau"],
           yticks=[0, LEVEL], over=0.4, origin=(0, lo), zero="")
    a.segment((0, LEVEL), (end + 1, LEVEL), color="muted", width=0.6, dash="dashed")
    a.curve([(float(n), float(PATH[n])) for n in range(TAU + 1)], color="muted", width=0.8)
    a.curve([(float(n), float(PATH[n])) for n in range(TAU, end + 1)], color="series1", width=0.9)
    a.point((float(TAU), float(LEVEL)), color="series2", r=2.0)
    a.caption = r"one path, cut at $\tau$"
    b.axes(-AFTER - 1, AFTER + 1, 0, 0.2, xlabel="d", ylabel="", xticks=[-10, 0, 10, 20], yticks=[0.1, 0.2],
           over=0.02, origin=(-AFTER - 1, 0), zero="")
    for v, f in zip(VALS, FREQ):
        b.region([(v - 0.8, 0), (v + 0.8, 0), (v + 0.8, float(f)), (v - 0.8, float(f))], color="series1",
                 edge="series1", width=0.3)
    for v, p in zip(VALS, PMF):
        b.point((float(v), float(p)), color="series2", r=1.3)
    b.caption = r"$X_{\tau + 20} - X_\tau$ in $10\,000$ runs"
