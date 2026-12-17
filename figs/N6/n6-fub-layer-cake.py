"""N6, Chapter 7, fig:fub-layer-cake. The region under a graph, cut in two ways.

The function is f(x) = |sin(pi x)| on [0, 2], with integral 4/pi. Left: the region under its graph. The vertical
segment over x = 0.3 has the length f(0.3), and the horizontal cut at the height t = 0.6 is the set {f > t}, two
intervals, drawn on the x axis. Right: the function lambda(t) = m{f > t} = 2 - (4/pi) arcsin t for 0 <= t <= 1.
The area under it is again 4/pi: this is the layer-cake formula.

The program checks lambda against a count on a grid of 40000 points, and both areas against 4/pi.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return abs(math.sin(math.pi * x))


def lam(t):
    return 2 - (4 / math.pi) * math.asin(t)


N = 40000
MID = [2 * (i + 0.5) / N for i in range(N)]
for t in (0.1, 0.4, 0.6, 0.9):
    assert abs(sum(1 for x in MID if f(x) > t) * 2 / N - lam(t)) < 1e-3
assert abs(sum(map(f, MID)) * 2 / N - 4 / math.pi) < 1e-6
T = [(i + 0.5) / N for i in range(N)]
assert abs(sum(map(lam, T)) / N - 4 / math.pi) < 1e-4
X0, T0 = 0.3, 0.6
a0 = math.asin(T0) / math.pi
SET = [(a0, 1 - a0), (1 + a0, 2 - a0)]

ALT = ("Two panels. Left: two arches of the graph of the absolute value of sine over [0, 2], with the region under "
       "them shaded. A vertical segment rises from the axis to the graph, and a dashed horizontal line at height t "
       "cuts both arches; the two intervals where the graph is above it are drawn thick on the x axis. Right: a "
       "decreasing curve from 2 at t = 0 to 0 at t = 1, with the area under it shaded.")


@figure("n6-fub-layer-cake", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def layer_cake(a, b):
    xs = [2 * k / 400 for k in range(401)]
    a.axes(0, 2.1, 0, 1.1, xlabel="x", ylabel="", xticks=[1, 2], yticks=[T0, 1], yticklabels=["t", "1"],
           over=0.12)
    a.region([(0, 0)] + [(x, f(x)) for x in xs] + [(2, 0)], color="accent", k=0.82)
    a.function(f, 0, 2, n=400, color="accent", width=1.1)
    a.segment((X0, 0), (X0, f(X0)), color="ink", width=1.6)
    a.label((X0, 0.3), "f(x)", pos="right", size="footnotesize")
    a.helper((0, T0), (2.05, T0))
    for lo, hi in SET:
        a.segment((lo, T0), (hi, T0), color="accent", width=1.6)
        a.segment((lo, 0), (hi, 0), color="accent", width=2.4)
    a.caption = r"$f$ and $\{f > t\}$"
    b.axes(0, 1.1, 0, 2.1, xlabel="t", ylabel="", xticks=[T0, 1], xticklabels=["t", "1"], yticks=[1, 2], over=0.12)
    ts = [k / 400 for k in range(401)]
    b.region([(0, 0)] + [(t, lam(t)) for t in ts] + [(1, 0)], color="accent", k=0.82)
    b.function(lam, 0, 1, n=400, color="accent", width=1.1)
    b.segment((T0, 0), (T0, lam(T0)), color="ink", width=1.6)
    b.caption = r"$t \mapsto m\{f > t\}$"
