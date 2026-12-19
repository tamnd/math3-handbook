"""C4, Chapter 4, fig:ldual-max-entropy. The distribution of largest entropy on the faces of a die with mean 4.5.

The dual function is phi(theta) = log Z(theta) - 4.5 theta with Z(theta) = sum of e^(k theta) over k = 1, ..., 6, and
p_k is proportional to e^(k theta). The program runs Newton's method on phi from theta = 0, as
alg:ldual-max-entropy does (no backtracking is needed here), and checks the mean 4.5, the ratio r = e^theta of about
1.449, the probabilities in the caption, and that the entropy is larger than the entropy of other distributions with
the mean 4.5 (random ones, moved to the right mean along a fixed direction)."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

K = np.arange(1, 7)
M = 4.5


def gibbs(t):
    w = np.exp(t * K)
    return w / w.sum()


theta, steps = 0.0, 0
while True:
    p = gibbs(theta)
    grad = p @ K - M
    if abs(grad) < 1e-12:
        break
    theta -= grad / (p @ (K * K) - (p @ K) ** 2)
    steps += 1
P = gibbs(theta)
H = -(P @ np.log(P))
assert steps == 4 and abs(P @ K - M) < 1e-12
assert abs(math.exp(theta) - 1.449254) < 1e-6 and abs(H - 1.6135811) < 1e-6
assert np.allclose(P, (0.054, 0.079, 0.114, 0.165, 0.240, 0.347), atol=5e-4)
rng = np.random.default_rng(4)
D = K - 3.5                              # adding a multiple of D moves the mean and keeps the sum
for _ in range(2000):
    q = rng.dirichlet(np.ones(6))
    q = q + (M - q @ K) / (D @ K) * D
    if q.min() > 0:
        assert -(q @ np.log(q)) <= H + 1e-12

ALT = ("A bar chart with six bars over the faces 1 to 6 of a die. The bars grow from left to right, from about 0.054 "
       "to about 0.347, each about 1.45 times the one before. A dashed horizontal line at the height 1/6 marks the "
       "uniform distribution.")


@figure("c4-ldual-max-entropy", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def max_entropy(c):
    c.view(-0.2, 7.0, -0.05, 0.47)
    c.axes(0.2, 6.6, 0, 0.38, xlabel="k", ylabel="p_k", xticks=[], yticks=[0.1, 0.2, 0.3], over=0.04)
    for k, pk in zip(K, P):
        c.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, pk), (k - 0.3, pk)], color="accent", k=0.6, edge="ink")
        c.label((k, 0), f"{k}", pos="below", size="footnotesize")
        c.label((k, pk), f"{pk:.3f}", pos="above", size="scriptsize")
    c.segment((0.4, 1 / 6), (6.6, 1 / 6), color="muted", width=0.7, dash="dashed")
    c.label((0.4, 1 / 6), "\\tfrac16", pos="left", size="footnotesize", color="muted")
