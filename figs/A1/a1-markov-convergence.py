"""A1, Chapter 9, fig:markov-convergence. The states of the weather chain on the triangle of probability vectors.

The probability vectors x = (x1, x2, x3) are drawn flat with x -> x1 E1 + x2 E2 + x3 E3 for the corners
E1 = (0, 0), E2 = (2, 0), E3 = (1, sqrt 3). From each corner, x_k = P^k x0 for k = 0, ..., 8 with
P = [[0.7, 0.3, 0.3], [0.2, 0.6, 0.2], [0.1, 0.1, 0.5]]. The method: the program iterates P and asserts that
x_k - q = 0.4^k (x0 - q) with q = (1/2, 1/3, 1/6), so that the points lie on the segment from x0 to q and each step
covers 60% of the rest of the way.
"""

import math

import numpy as np

from mhb.figlib import figure, style

P = np.array([[0.7, 0.3, 0.3], [0.2, 0.6, 0.2], [0.1, 0.1, 0.5]])
Q = np.array([1 / 2, 1 / 3, 1 / 6])
assert np.allclose(P @ Q, Q)
E = np.array([[0.0, 0.0], [2.0, 0.0], [1.0, math.sqrt(3)]])
K = 8
RUNS = []
for x0 in np.eye(3):
    xs = [x0]
    for _ in range(K):
        xs.append(P @ xs[-1])
    for k, x in enumerate(xs):
        assert np.allclose(x - Q, 0.4 ** k * (x0 - Q))
    RUNS.append([tuple(E.T @ x) for x in xs])
NAMES = ["sunny $(1, 0, 0)$", "cloudy $(0, 1, 0)$", "rainy $(0, 0, 1)$"]
SPOT = ["below", "below", "above"]
ALT = ("A triangle with corners marked sunny, cloudy and rainy. From each corner a row of dots runs on a straight "
       "line to a common point inside, marked q, with the dots getting closer together near q.")


@figure("a1-markov-convergence", size=(3.2, 2.7), alt=ALT)
def markov_convergence(c):
    c.region([tuple(p) for p in E], color="accent", k=0.92, edge="muted", width=style.CTRL)
    for j, run in enumerate(RUNS):
        c.polyline(run, color="muted", width=style.CTRL)
        for k, p in enumerate(run):
            c.point(p, color="ink", r=1.5 if k == 0 else 1.1)
        c.text(run[0], NAMES[j], pos=SPOT[j], size="footnotesize")
    q = tuple(E.T @ Q)
    c.point(q, label=r"\mathbf{q}", pos="above right", color="accent", r=2.0)
    c.label(RUNS[2][1], r"\mathbf{x}_1", pos="right", size="footnotesize")
