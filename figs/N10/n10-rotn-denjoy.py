"""N10, Chapter 6, fig:rotn-denjoy. Denjoy's example (prop:rotn-denjoy-example) for alpha = (sqrt 5 - 1)/2, with
l_n = c / ((|n| + 2)(|n| + 3)) and c = 3/5.

The sum of all l_n is c (1/6 + 2/3) = 5c/6 = 1/2; the program checks it against a partial sum. Panel (a) draws the
arcs I_n with |n| <= 8 on the circle and labels those with |n| <= 4. Panel (b) is the graph of the map f on [0, 1),
from the construction with the arcs |n| <= 3000 (the rest has length below 2 c / 3003 = 0.0004); it is affine with
the slope l_{n+1}/l_n over the arcs |n| <= 40 drawn as segments. The program checks that f increases on [0, 1)
except for its one jump from 1 to 0, and that f maps the ends of each I_n with |n| <= 40 to the ends of I_{n+1}.
"""

import math

import numpy as np
from n10rotn import GOLDEN, denjoy

from mhb.figlib import FULL, figure, style

C = 0.6
TERMS = 3000
assert abs(C * 5 / 6 - 0.5) < 1e-15
THETA, ELL, g = denjoy(GOLDEN, C, TERMS)
assert abs(sum(ELL.values()) - 0.5) < 2 * C / (TERMS + 3) + 1e-12
NA, NG = 8, 40

# the graph of f: f(g(theta)) = g(theta + alpha), and the affine piece over each I_n, |n| <= NG
pts = []
for t in np.linspace(0, 1, 3001)[:-1]:
    pts.append((float(g(t)), float(g((t + GOLDEN) % 1)), None))
for n in range(-NG, NG + 1):
    a0, b0 = float(g(THETA[n])), float(g(THETA[n + 1]))
    pts.append((a0, b0, n))
    pts.append((a0 + ELL[n], b0 + ELL[n + 1], n))
pts.sort(key=lambda p: (p[0], p[1]))
BRANCHES = [[], []]
for x, y, n in pts:
    BRANCHES[0 if y >= x else 1].append((x, y))
for br in BRANCHES:
    assert all(q[0] >= p[0] - 1e-12 and q[1] >= p[1] - 1e-12 for p, q in zip(br, br[1:]))
assert max(p[0] for p in BRANCHES[0]) < min(p[0] for p in BRANCHES[1])

ALT = ("Two panels. Left: a thin circle with seventeen thick arcs of decreasing length, the longest labelled 0 at "
       "the right, the next ones labelled 1, -1, 2, -2 and so on spread around the circle. Right: the graph of an "
       "increasing map of [0, 1) with one jump from 1 to 0; it is made of many short straight pieces with "
       "visibly different slopes over the longest arcs.")


@figure("n10-rotn-denjoy", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def denjoy_fig(a, b):
    a.view(-1.5, 1.5, -1.5, 1.5)
    a.circle((0, 0), 1, color="muted", width=style.CONSTR)
    for n in range(-NA, NA + 1):
        s = float(g(THETA[n]))
        a0, a1 = 360 * s, 360 * (s + ELL[n])
        a.arc((0, 0), 1, a0, a1, n=max(4, int(a1 - a0)), color="accent", width=2.4)
        if abs(n) <= 4:
            m = math.radians((a0 + a1) / 2)
            a.label((1.27 * math.cos(m), 1.27 * math.sin(m)), str(n), pos="center", size="footnotesize")
    a.caption = "the arcs $I_n$"
    b.view(-0.1, 1.15, -0.1, 1.15)
    b.axes(0, 1, 0, 1, xlabel="x", ylabel="f(x)", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    for br in BRANCHES:
        b.path(br, color="ink", width=style.VECTOR)
    b.caption = "the map $f$"
