"""C17, Chapter 4, fig:frdl-sion. The sublevel sets in the first step of Komiya's proof.

f(x, y) = (1 - y)(x - 0.2)^2 + y(x - 0.8)^2 on [0, 1] x [0, 1] is convex in x and linear in y, and
min_x max_y f = max_y min_x f = 0.09. Take y_1 = 0, y_2 = 1 and the level beta = 0.06 < 0.09. (a) The sets
A = {f(., y_1) <= beta} and B = {f(., y_2) <= beta} are disjoint intervals. (b) For z_t = t the sublevel set
{x : f(x, z_t) <= beta} lies in A for small t and in B for t near 1, and it is empty between. The program checks
these facts on a grid.
"""

import numpy as np

from mhb.figlib import FULL, figure

BETA = 0.06
XS = np.linspace(0, 1, 10001)
TS = np.linspace(0, 1, 2001)


def f(x, y):
    return (1 - y) * (x - 0.2) ** 2 + y * (x - 0.8) ** 2


MAXMIN = max(np.min(f(XS, t)) for t in TS)
MINMAX = np.min(np.maximum(f(XS, 0.0), f(XS, 1.0)))
assert abs(MAXMIN - 0.09) < 1e-9 and abs(MINMAX - 0.09) < 1e-7
R = np.sqrt(BETA)
A1, B0 = 0.2 + R, 0.8 - R
assert abs(A1 - 0.44494897) < 1e-8 and abs(B0 - 0.55505103) < 1e-8 and A1 < B0
T1, T2 = (1 - np.sqrt(1 / 3)) / 2, (1 + np.sqrt(1 / 3)) / 2   # 0.36 t (1 - t) = beta


def sub(t):
    """The interval {x in [0, 1] : f(x, t) <= beta}, or None."""
    m, q = 0.2 + 0.6 * t, BETA - 0.36 * t * (1 - t)
    if q < 0:
        return None
    return max(0.0, m - np.sqrt(q)), min(1.0, m + np.sqrt(q))


for t in TS:
    s = sub(t)
    inside = XS[f(XS, t) <= BETA + 1e-12]
    if s is None:
        assert inside.size == 0 and T1 - 1e-3 < t < T2 + 1e-3
        continue
    assert abs(inside.min() - s[0]) < 2e-4 and abs(inside.max() - s[1]) < 2e-4
    assert s[1] <= A1 + 1e-12 or s[0] >= B0 - 1e-12, t

LOBE1 = [t for t in TS if t <= T1]
LOBE2 = [t for t in TS if t >= T2]

ALT = ("Two panels. (a) Two parabolas over the interval from 0 to 1 with their lowest points at 0.2 and 0.8, a "
       "dashed horizontal line at the level 0.06, and on the x axis two disjoint thick intervals A and B where the "
       "parabolas are below the line. (b) In the square of t and x, two shaded regions: one at the left with x "
       "inside A, one at the right with x inside B, and an empty band of t in between.")


@figure("c17-frdl-sion", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def sion(a, b):
    a.view(-0.15, 1.2, -0.2, 1.35)
    a.axes(0, 1.05, 0, 1.15, xlabel="x", ylabel="", xticks=[1], yticks=[0.5, 1], yticklabels=["0.1", "0.2"],
           over=0.1)
    a.function(lambda x: 5 * f(x, 0.0), 0, 0.68, n=200, color="accent")
    a.function(lambda x: 5 * f(x, 1.0), 0.32, 1, n=200, color="accent")
    a.segment((0, 5 * BETA), (1.0, 5 * BETA), color="ink", width=0.6, dash="dashed")
    a.segment((0, 0), (A1, 0), color="ink", width=2.0)
    a.segment((B0, 0), (1, 0), color="ink", width=2.0)
    a.label((A1 / 2, 0.0), "A", pos="below", size="footnotesize")
    a.label(((B0 + 1) / 2, 0.0), "B", pos="below", size="footnotesize")
    a.label((1.0, 5 * BETA), r"\beta", pos="right", size="footnotesize")
    a.caption = r"$f(\cdot, y_1)$, $f(\cdot, y_2)$ and the level $\beta$"
    b.view(-0.12, 1.18, -0.14, 1.2)
    b.axes(0, 1.05, 0, 1.05, xlabel="t", ylabel="x", xticks=[0.5, 1], yticks=[0.5, 1], over=0.1)
    for lobe in (LOBE1, LOBE2):
        lo = [(t, sub(t)[0]) for t in lobe]
        hi = [(t, sub(t)[1]) for t in reversed(lobe)]
        b.region(lo + hi, color="accent", edge="accent")
    b.segment((0, A1), (1, A1), color="muted", width=0.5, dash="dashed")
    b.segment((0, B0), (1, B0), color="muted", width=0.5, dash="dashed")
    b.label((0.32, 0.2), r"\subseteq A", pos="center", size="footnotesize")
    b.label((0.68, 0.82), r"\subseteq B", pos="center", size="footnotesize")
    b.caption = r"the sets $\{f(\cdot, z_t) \le \beta\}$ for $t \in [0, 1]$"
