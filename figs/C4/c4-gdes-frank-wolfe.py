"""C4, Chapter 6, fig:gdes-frank-wolfe. The Frank-Wolfe method on the problem of fig:gdes-projected.

The triangle C: x >= 0, y >= 0, x + y <= 1 is the standard simplex of R^3 in the coordinates (x, y) = (s_1, s_2) of
s = (s_0, s_1, s_2), and f(x, y) = ((x - 1)^2 + 4 (y - 0.8)^2)/2, with x* = (0.36, 0.64) and f* = 0.256. Each step
takes the corner s_k of C with the least value of <grad f(x_k), s> and moves to x_k + gamma_k (s_k - x_k) with
gamma_k = 2/(k + 2). From x_0 = (0, 0) the iterates are x_1 = (0, 1), x_2 = (2/3, 1/3), x_3 = (1/3, 2/3),
x_4 = (3/5, 2/5), x_5 = (2/5, 3/5), x_6 = (2/7, 5/7): after the first step they stay on the edge x + y = 1 and move
toward its two corners in turn. The program runs 1000 steps in exact arithmetic for the first ten and in floating
point after, and checks f(x_k) - f* <= 16/(k + 2) (here L = 4 and the diameter of C is sqrt 2), the Frank-Wolfe gap
<grad f(x_k), x_k - s_k> >= f(x_k) - f*, and the values of the test TestFrankWolfe: f - f* = 1.524, 0.324, 0.235,
0.00178, 0.144, 0.004 for k = 0, ..., 5, 0.0085 at k = 10, 3.4e-4 at k = 100 and 6.6e-7 at k = 1000."""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

FSTAR = 0.256
CORNERS = [(0, 0), (1, 0), (0, 1)]


def f(p):
    return ((p[0] - 1) ** 2 + 4 * (p[1] - Fr(4, 5)) ** 2) / 2


def grad(p):
    return (p[0] - 1, 4 * (p[1] - Fr(4, 5)))


def run(n, x0, num):
    xs, gaps = [x0], []
    for k in range(n):
        x = xs[-1]
        g = grad(x)
        val = [g[0] * c[0] + g[1] * c[1] for c in CORNERS]
        j = min(range(3), key=lambda i: val[i])
        s = CORNERS[j]
        gam = num(2) / (k + 2)
        gaps.append(g[0] * x[0] + g[1] * x[1] - val[j])
        xs.append((x[0] + gam * (s[0] - x[0]), x[1] + gam * (s[1] - x[1])))
    return xs, gaps


EX, _ = run(10, (Fr(0), Fr(0)), Fr)
assert EX[1:7] == [(0, 1), (Fr(2, 3), Fr(1, 3)), (Fr(1, 3), Fr(2, 3)), (Fr(3, 5), Fr(2, 5)), (Fr(2, 5), Fr(3, 5)),
                   (Fr(2, 7), Fr(5, 7))]
assert all(x[0] + x[1] == 1 for x in EX[1:])
XS, GAPS = run(1000, (0.0, 0.0), float)
H = [float(f(x)) - FSTAR for x in XS]
for k in range(1, 1001):
    assert H[k] <= 16 / (k + 2) + 1e-12
for k in range(1000):
    assert H[k] <= GAPS[k] + 1e-12
for k, v in ((0, 1.524), (1, 0.324), (2, 0.2351), (3, 0.00178), (4, 0.144), (5, 0.004), (10, 0.00846),
             (100, 0.000341), (1000, 6.64e-7)):
    assert abs(H[k] - v) < 5e-3 * v, (k, H[k])


def ellipse(c, n=160):
    a, b = math.sqrt(2 * c), math.sqrt(c / 2)
    return [(1 + a * math.cos(2 * math.pi * i / n), 0.8 + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


def hop(p, q, out):
    """A curved arrow from p to q: a parabolic arc that bulges by `out` times its length along the normal
    (1, 1)/sqrt 2 of the edge (outward for out > 0)."""
    d = math.dist(p, q)
    pts = []
    for i in range(25):
        u = i / 24
        b = 4 * u * (1 - u) * out * d / math.sqrt(2)
        pts.append((p[0] + u * (q[0] - p[0]) + b, p[1] + u * (q[1] - p[1]) + b))
    return pts


def P(p):
    return (float(p[0]), float(p[1]))


LOGY = -7.0
SY = 0.4                             # panel (b): one decade is 0.4 units high


def lg(v):
    return SY * max(math.log10(v), LOGY)


ALT = ("Two panels. (a) The triangle with the ellipse of f = f* touching its slanted edge at x*. An arrow goes from "
       "the corner (0, 0) up the left edge to the corner (0, 1); then curved arrows, on the two sides of the slanted "
       "edge in turn, jump back and forth along it, each jump shorter, between points that close in on x*. (b) A "
       "log-log plot against k from 1 to 1000: a straight dashed line for the bound 16/(k + 2), a jagged band for the "
       "Frank-Wolfe gap below it, and a jagged band for f(x_k) - f* below that, which reaches down past 10^-7 at some "
       "steps.")


@figure("c4-gdes-frank-wolfe", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def frank_wolfe(a, b):
    a.view(-0.15, 1.12, -0.12, 1.12)
    a.region(CORNERS, color="muted", edge="ink")
    a.polygon(ellipse(FSTAR), color="accent", width=0.8)
    a.arrow((-0.04, 0.02), (-0.04, 0.98), color="ink", width=0.7)
    for k in range(1, 6):
        a.path(hop(P(EX[k]), P(EX[k + 1]), 0.2 if k % 2 else -0.2), color="ink", width=0.6, arrow="->")
    a.point((0, 0), label="x_0", pos="below left", size="footnotesize")
    a.point((0, 1), label="x_1", pos="left", size="footnotesize")
    for k, pos in ((2, "right"), (3, "left")):
        a.point(P(EX[k]), label=f"x_{k}", pos=pos, size="footnotesize")
    for k in (4, 5, 6):
        a.point(P(EX[k]), r=1.2)
    a.point((0.36, 0.64), color="accent", r=1.4)
    a.label((0.22, 0.2), "C", size="")
    a.caption = "the iterates"
    b.view(-0.3, 3.45, SY * LOGY - 0.35, SY * 1.6)
    b.axes(0, 3.1, SY * LOGY, SY * 1.2, xlabel="k", ylabel="", xticks=[0, 1, 2, 3],
           xticklabels=["1", "10", "10^2", "10^3"], yticks=[SY * v for v in (-6, -4, -2, 0)],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], origin=(0, SY * LOGY), zero="", over=0.12)
    ks = range(1, 1001)
    b.polyline([(math.log10(k), lg(GAPS[k])) for k in ks if k < 1000], color="muted", width=0.4)
    b.polyline([(math.log10(k), lg(H[k])) for k in ks], color="accent", width=0.4)
    b.segment((0, lg(16 / 3)), (3, lg(16 / 1002)), color="ink", width=0.8, dash="dashed")
    b.label((1.4, lg(16 / 27)), r"\tfrac{16}{k + 2}", pos="above right", size="footnotesize")
    b.label((3.02, lg(2.5e-3)), r"\text{gap}", pos="right", size="footnotesize", color="muted")
    b.label((0.05, lg(1e-6)), r"f(x_k) - f^*", pos="right", size="footnotesize", color="accent")
    b.caption = "$f(x_k) - f^*$ and the gap"
