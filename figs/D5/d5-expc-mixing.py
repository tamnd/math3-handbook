"""D5, Chapter 12, fig:expc-mixing. The lemma on edge counts for the Paley graph on 101 vertices.

The program computes the eigenvalues, checks d = 50 and lambda = (1 + sqrt(101))/2, and takes 300 random pairs (S, T).
For 300 more pairs S is random, and T has the vertices with the most, or with the fewest, neighbours in S. It checks the
inequality for all pairs.
"""

import random
from math import sqrt

import numpy as np

from mhb.figlib import FULL, figure, tint

N, D = 101, 50
SQUARES = {x * x % N for x in range(1, N)}
A = np.array([[int((x - y) % N in SQUARES) for y in range(N)] for x in range(N)])
assert (A == A.T).all() and (A.sum(axis=0) == D).all()
EIG = np.linalg.eigvalsh(A)
LAM = (1 + sqrt(N)) / 2
assert abs(EIG[-1] - D) < 1e-9 and abs(max(abs(EIG[:-1])) - LAM) < 1e-9

rng = random.Random(1)
FREE, CHOSEN = [], []
for k in range(600):
    s, t = rng.randint(1, N), rng.randint(1, N)
    S = rng.sample(range(N), s)
    near = A[S].sum(axis=0)
    if k < 300:
        T = rng.sample(range(N), t)
    else:
        order = sorted(range(N), key=lambda v: near[v])
        T = order[:t] if k % 2 else order[-t:]
    e = int(near[T].sum())
    assert abs(e - D * s * t / N) <= LAM * sqrt(s * t) + 1e-9
    (FREE if k < 300 else CHOSEN).append((sqrt(s * t), e - D * s * t / N))
MAX = max(abs(y) for _, y in FREE), max(abs(y) for _, y in CHOSEN)
print("largest differences", MAX)

ALT = ("A plot of the difference between the edge count and its expected value, over the root of |S||T| from 0 to 101. Two "
       "lines from 0 open a wedge up to 558 and down to -558. The points of random pairs are close to the axis, and the "
       "points of chosen pairs form two bands inside the wedge.")


@figure("d5-expc-mixing", size=(FULL, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.polygon([(0, 0), (101, LAM * 101), (101, -LAM * 101)], fill=tint("light", 0.55), color="light", width=0.3)
    c.axes(0, 101, -560, 560, xlabel="", ylabel="", xticks=(), yticks=[-500, -250, 0, 250, 500], over=0,
           zero="0")
    c.segment((0, 0), (101, LAM * 101), color="ink", width=1.0)
    c.segment((0, 0), (101, -LAM * 101), color="ink", width=1.0)
    for x in (0, 25, 50, 75, 100):
        c.tick((x, -575), (0, 1))
        c.label((x, -575), str(x), pos="below", size="footnotesize", gap=2.6)
    c.points(CHOSEN, color="series2", r=1.0, hollow=True)
    c.points(FREE, color="series1", r=1.0)
    c.label((64, 400), r"\lambda \sqrt{|S||T|}", pos="above left", size="footnotesize")
    c.label((64, -400), r"-\lambda \sqrt{|S||T|}", pos="below left", size="footnotesize")
    c.label((101, 0), r"\sqrt{|S||T|}", pos="right", size="footnotesize")
    c.label((2, 520), r"e(S, T) - \frac{d|S||T|}{N}", pos="right", size="footnotesize")
