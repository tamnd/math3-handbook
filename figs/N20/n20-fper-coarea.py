"""N20, Chapter 6, fig:fper-coarea. Superlevel sets of a function on the line and of a function on the plane.

(a) u(x) = 0.62 exp(-(x - 1.1)^2 / 0.35) + 0.9 exp(-(x - 2.9)^2 / 0.3) + 0.3 exp(-(x - 4.6)^2 / 0.3) with four levels. The number of
the end points of {u > t} is counted from the changes of sign on a grid, and the integral of the count is compared with the
variation. (b) v(x, y) = exp(-|z - p|^2) + exp(-|z + p|^2) with p = (1.2, 0). Here {v > t} is y^2 < log(g(x) / t), so the boundary has
a formula. The program computes the four lengths and compares the integral of the lengths over t with the integral of |grad v|.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def u(x):
    return 0.62 * np.exp(-(x - 1.1) ** 2 / 0.35) + 0.9 * np.exp(-(x - 2.9) ** 2 / 0.3) + 0.3 * np.exp(-(x - 4.6) ** 2 / 0.3)


X = np.linspace(-1, 7, 80001)
LEVELS = (0.15, 0.35, 0.5, 0.75)


def cuts(t):
    s = u(X) - t
    k = np.nonzero(s[1:] * s[:-1] < 0)[0]
    return X[k]


assert [len(cuts(t)) for t in LEVELS] == [6, 4, 4, 2]
T = (np.arange(4000) + 0.5) / 4000
assert abs(np.mean([len(cuts(t)) for t in T]) - np.abs(np.diff(u(X))).sum()) < 5e-3

A = 1.2


def g(x):
    return np.exp(-(x - A) ** 2) + np.exp(-(x + A) ** 2)


def pieces(t, n=4001):
    """The upper boundary curves of {v > t}: one or two graphs, with the parameter dense at the ends."""
    fine = np.linspace(-4, 4, 160001)
    inside = g(fine) > t
    k = np.nonzero(inside[1:] != inside[:-1])[0]
    ends = []
    for i in k:
        a, b = fine[i], fine[i + 1]
        for _ in range(60):
            m = (a + b) / 2
            if (g(m) > t) == inside[i]:
                a = m
            else:
                b = m
        ends.append((a + b) / 2)
    out = []
    for a, b in zip(ends[::2], ends[1::2]):
        x = (a + b) / 2 - (b - a) / 2 * np.cos(np.linspace(0, math.pi, n))
        out.append(np.stack([x, np.sqrt(np.maximum(np.log(g(x) / t), 0))], axis=1))
    return out


def length(t):
    return 2 * sum(np.linalg.norm(np.diff(p, axis=0), axis=1).sum() for p in pieces(t))


PLANE = (0.2, 0.4, 0.6, 0.8)
LEN = [length(t) for t in PLANE]
assert [len(pieces(t)) for t in PLANE] == [1, 1, 2, 2]
top = g(np.linspace(1, 1.4, 4001)).max()
S = (np.arange(400) + 0.5) / 400
left = sum(length(t * top) for t in S) * top / 400
Y = np.linspace(-5, 5, 1001)
xx, yy = np.meshgrid(Y, Y, indexing="ij")
e1, e2 = np.exp(-(xx - A) ** 2 - yy ** 2), np.exp(-(xx + A) ** 2 - yy ** 2)
right = np.hypot(2 * (xx - A) * e1 + 2 * (xx + A) * e2, 2 * yy * (e1 + e2)).sum() * 0.01 ** 2
assert abs(left - right) < 0.02 * right, (left, right)
for got, want in zip(LEN, (13.009, 11.405, 9.232, 6.063)):
    assert abs(got - want) < 6e-3, LEN
ALT = ("In (a) the graph of a function with three bumps over the line and four horizontal levels. On each level the parts where the "
       "function is larger are marked, with 6, 4, 4 and 2 end points. In (b) four nested regions around two centers. The two "
       "larger ones are connected, and the two smaller ones have two parts.")


@figure("n20-fper-coarea", size=(FULL * 0.95, 2.1), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def draw(a, b):
    a.aspect = "auto"
    a.axes(0, 5.8, 0, 1, xlabel="x", ylabel="u", xticks=(), yticks=list(LEVELS), over=0.12)
    x = np.linspace(0, 5.8, 241)
    a.path(np.stack([x, u(x)], axis=1), color="ink", width=0.8)
    for t in LEVELS:
        e = cuts(t)
        for p, q in zip(e[::2], e[1::2]):
            a.segment((p, t), (q, t), color="accent", width=1.6)
        for p in e:
            a.point((p, t), color="accent", r=1.5)
    for t, k in zip(PLANE, (0.9, 0.78, 0.62, 0.42)):
        for p in pieces(t, 61):
            loop = np.vstack([p, p[::-1] * (1, -1)])
            b.path(loop, closed=True, color="accent", width=0.8, fill=tint("accent", k), layer=1)
    for t, l, y in zip(PLANE, LEN, (0.98, 0.33, -0.33, -0.98)):
        b.label((2.75, y), rf"t = {t}: \ {l:.2f}", pos="right", gap=2)
