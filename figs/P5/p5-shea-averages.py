"""P5, Chapter 3, fig:shea-averages. The averages h_k and g_k for two laws of four bits.

h_k is the mean of H(X_S) over the sets S with k elements, divided by k, and g_k is the same mean for the entropy of X_S
if the other variables are known. The program computes both from the list of words and checks the chain of inequalities.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

STAIRS = [(0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1)]
PARITY = [(a, b, c, (a + b + c) % 2) for a, b, c in itertools.product((0, 1), repeat=3)]


def entropy(words, s):
    parts = [tuple(w[i] for i in s) for w in words]
    p = np.array([parts.count(v) for v in set(parts)]) / len(words)
    return float(-(p * np.log2(p)).sum())


def averages(words):
    h, g = [], []
    for k in range(1, 5):
        sets = list(itertools.combinations(range(4), k))
        rest = [tuple(i for i in range(4) if i not in s) for s in sets]
        h.append(np.mean([entropy(words, s) for s in sets]) / k)
        g.append(np.mean([entropy(words, range(4)) - entropy(words, r) for r in rest]) / k)
    assert np.all(np.diff(h) <= 1e-12) and np.all(np.diff(g) >= -1e-12) and np.isclose(h[-1], g[-1])
    return h, g


ONE, TWO = averages(STAIRS), averages(PARITY)
assert np.allclose(ONE, [[0.846, 0.723, 0.641, 0.580], [0.4, 0.438, 0.492, 0.580]], atol=5e-4)
assert np.allclose(TWO, [[1, 1, 1, 0.75], [0, 0.5, 2 / 3, 0.75]])

ALT = ("Two panels with k from 1 to 4 on the horizontal axis. Left: the upper line falls from 0.846 to 0.580, and the "
       "lower dashed line rises from 0.4 to 0.580. Right: the upper line is 1 for k = 1, 2, 3 and falls to 0.75, and "
       "the lower dashed line rises from 0 over 0.5 and 0.667 to 0.75.")


@figure("p5-shea-averages", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for c, (h, g), end in ((a, ONE, "0.580"), (b, TWO, "0.75")):
        c.axes(0, 4.2, 0, 1.05, xlabel="k", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.12)
        c.polyline([(k + 1, v) for k, v in enumerate(h)], color="accent", width=1.2)
        c.polyline([(k + 1, v) for k, v in enumerate(g)], color="ink", width=0.9, dash="dashed")
        for k in range(3):
            c.point((k + 1, h[k]), color="accent", r=2.2)
            c.point((k + 1, g[k]), color="ink", hollow=True, r=2.2)
        c.point((4, h[3]), color="accent", r=2.2)
        c.label((4, h[3]), end, pos="below", size="footnotesize", gap=6)
        c.label((1, h[0]), "h_1", pos="above", size="footnotesize", gap=5, color="accent")
        c.label((2, g[1]), "g_2", pos="below right", size="footnotesize", gap=4)
    a.caption = "five words"
    b.caption = "three bits and their sum"
