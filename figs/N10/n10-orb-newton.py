"""N10, Chapter 1, fig:orb-newton. Newton's method as a map.

(a) N(x) = (x + 2/x)/2 for x^2 - 2, cobweb from x_0 = 3: the iterates 3, 1.8333, 1.4621, 1.4150, 1.41421 decrease to
sqrt 2, where N'(sqrt 2) = 0. (b) N(x) = (x - 1/x)/2 for x^2 + 1, which has no real root: the cobweb from x_0 = 1.3
wanders. The program checks the iterates of (a), that N(x) = cot(2 theta) when x = cot(theta), so that the map of (b)
is the doubling of the angle theta, and that the orbit of 1.3 does not settle: its first 10 steps stay in |x| < 2.2 and
visit both x > 1 and x < -1.
"""

import math

from mhb.figlib import FULL, figure, style


def na(x):
    return (x + 2 / x) / 2


def nb(x):
    return (x - 1 / x) / 2


A = [3.0]
for _ in range(5):
    A.append(na(A[-1]))
assert abs(A[3] - 1.414998) < 1e-6 and abs(A[4] - math.sqrt(2)) < 1e-6
assert abs(A[1] - 11 / 6) < 1e-15 and abs(A[2] - 1.4621212121) < 1e-9 and abs(A[-1] - math.sqrt(2)) < 1e-12
for th in [0.3, 0.7, 1.1, 2.0, 2.9]:
    assert abs(nb(1 / math.tan(th)) - 1 / math.tan(2 * th)) < 1e-12
B = [1.3]
for _ in range(10):
    B.append(nb(B[-1]))
assert all(abs(x) < 2.2 for x in B) and any(x > 1 for x in B) and any(x < -1 for x in B)
W = 3.2


def web(c, f, xs, lo, hi):
    pts = [(xs[0], 0.0)]
    for x, y in zip(xs, xs[1:]):
        if not (lo <= y <= hi):
            break
        pts += [(x, y), (y, y)]
    c.path(pts, color="accent", width=style.VECTOR)


def graph(c, f, lo, hi):
    for a, b in [(lo, -0.05), (0.05, hi)]:
        pts = [(a + (b - a) * k / 300, f(a + (b - a) * k / 300)) for k in range(301)]
        seg = []
        for p in pts:
            if lo <= p[1] <= hi:
                seg.append(p)
            elif len(seg) > 1:
                c.path(seg, color="ink", width=style.CURVE)
                seg = []
            else:
                seg = []
        if len(seg) > 1:
            c.path(seg, color="ink", width=style.CURVE)


ALT = ("Two graphs with the dashed diagonal. Left: on the positive axis the graph of (x + 2/x)/2 has a minimum at "
       "the square root of 2 on the diagonal; a staircase from 3 steps down to it in four steps. Right: the graph of "
       "(x - 1/x)/2 has two increasing branches on both sides of 0 and never meets the diagonal; a staircase from "
       "1.3 jumps between the branches without settling.")


@figure("n10-orb-newton", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def newton(a, b):
    a.view(-0.15, 3.35, -0.15, 3.35)
    a.axes(0, 3.2, 0, 3.2, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.1)
    a.path([(0, 0), (3.2, 3.2)], color="muted", width=style.CTRL, dash="dashed")
    pts = [(0.62 + k * (3.2 - 0.62) / 300, na(0.62 + k * (3.2 - 0.62) / 300)) for k in range(301)]
    a.path(pts, color="ink", width=style.CURVE)
    web(a, na, A, 0, 3.2)
    s = math.sqrt(2)
    a.point((s, s), r"\sqrt{2}", pos="below right", r=1.6)
    a.caption = r"$x^2 - 2$"
    b.view(-W - 0.15, W + 0.15, -W - 0.15, W + 0.15)
    b.axes(-W, W, -W, W, xlabel="x", ylabel="", xticks=[-2, 2], yticks=(), over=0.1, zero="")
    b.path([(-W, -W), (W, W)], color="muted", width=style.CTRL, dash="dashed")
    graph(b, nb, -W, W)
    web(b, nb, B, -W, W)
    b.caption = r"$x^2 + 1$"
