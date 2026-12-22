"""P4, Chapter 12, fig:ctm-optional. Exit of B_t + mu t from (-2, 1): probability of the end 1, and the mean time.

Each dot comes from 4000 exits with mesh 1/50, the bridge step and one generator with seed 12. The program checks each
dot against the formulas within four standard errors, and the place and the size of the largest mean time.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B, H, RUNS = 1.0, 2.0, 1 / 50, 4000


def prob(m):
    return B / (A + B) if abs(m) < 1e-9 else math.expm1(2 * m * B) / (math.exp(2 * m * B) - math.exp(-2 * m * A))


def mean(m):
    return A * B if abs(m) < 1e-6 else ((A + B) * prob(m) - B) / m


def exits(rng, m):
    x, live = np.zeros(RUNS), np.arange(RUNS)
    time, top = np.zeros(RUNS), np.zeros(RUNS, bool)
    k = 0
    while len(live):
        k += 1
        x0 = x[live]
        y = x0 + m * H + math.sqrt(H) * rng.standard_normal(len(live))
        pa = np.exp(-2 * np.maximum(A - x0, 0) * np.maximum(A - y, 0) / H)
        pb = np.exp(-2 * np.maximum(B + x0, 0) * np.maximum(B + y, 0) / H)
        up = (y > -B) & (rng.random(len(live)) < pa)
        down = ~up & (rng.random(len(live)) < pb)
        time[live], x[live] = k * H, y
        top[live[up]] = True
        live = live[~(up | down)]
    return top, time


rng = np.random.default_rng(12)
DOTS = []
for m in (-1.5, -1, -0.5, 0, 0.5, 1, 1.5):
    top, time = exits(rng, m)
    p, t = float(top.mean()), float(time.mean())
    assert abs(p - prob(m)) < 4 * math.sqrt(prob(m) * (1 - prob(m)) / RUNS)
    assert abs(t - mean(m)) < 4 * float(time.std()) / math.sqrt(RUNS) + H
    DOTS.append((m, p, t))
M = np.linspace(-0.5, 0.5, 100001)
T = [mean(float(m)) for m in M]
BEST = float(M[int(np.argmax(T))])
assert abs(BEST + 0.23) < 5e-3 and abs(max(T) - 2.0782) < 5e-5 and abs(prob(-0.5) - 0.3348) < 5e-5

ALT = ("Two panels over the drift from -2 to 2. In panel a a curve rises in the form of an S from near 0 to near 1, "
       "and seven dots lie on it. One of them is open, at the drift minus one half and a height of about one third. "
       "In panel b a curve has a peak of about 2.1 a little to the left of 0 and falls on both sides, and seven dots "
       "lie on it.")


@figure("p4-ctm-optional", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def optional(a, b):
    grid = [-2 + k / 25 for k in range(101)]
    a.axes(-2, 2, 0, 1, xlabel=r"\mu", ylabel=r"\mathbb{P}(X_\tau = 1)",
           origin=(-2, 0), xticks=[-2, -1, 0, 1, 2], yticks=[0.5, 1],
           over=0.1, zero="")
    b.axes(-2, 2, 0, 2.2, xlabel=r"\mu", ylabel=r"\mathbb{E}[\tau]",
           origin=(-2, 0), xticks=[-2, -1, 0, 1, 2], yticks=[1, 2], over=0.2,
           zero="")
    a.curve([(m, prob(m)) for m in grid], color="series1", width=1.0)
    b.curve([(m, mean(m)) for m in grid], color="series1", width=1.0)
    for m, p, t in DOTS:
        if m != -0.5:
            a.point((m, p), color="series2", r=1.7)
        b.point((m, t), color="series2", r=1.7)
    a.point((-0.5, prob(-0.5)), color="series2", hollow=True, r=2.2)
