"""N6, Chapter 1, fig:riem-slices. The sets {g > t} of a continuous function.

The function g on [0, 2] is 0.1 plus four bumps exp(-((x - c)/0.16)^2) of heights 0.8, 0.45, 0.78 and 0.55 at
c = 0.3, 0.8, 1.3 and 1.72. For t = 0.3, 0.5 and 0.7 the panel
marks the set {g > t} on the axis: 3, 4 and 2 open intervals, drawn with hollow ends. At each end the graph
crosses the dashed line y = t.

The program finds the sets from 40000 sample points and checks the number of intervals in each.
"""

import math

from mhb.figlib import FULL, figure


BUMPS = [(0.3, 0.8), (0.8, 0.45), (1.3, 0.78), (1.72, 0.55)]


def g(x):
    return 0.1 + sum(h * math.exp(-(((x - c) / 0.16) ** 2)) for c, h in BUMPS)


N = 40000
L = 2.0
XS = [L * (j + 0.5) / N for j in range(N)]
TS = [0.3, 0.5, 0.7]


def above(t):
    out, start = [], None
    for j, x in enumerate(XS):
        inside = g(x) > t
        if inside and start is None:
            start = L * j / N
        if not inside and start is not None:
            out.append((start, L * j / N))
            start = None
    if start is not None:
        out.append((start, L))
    return out


SETS = [above(t) for t in TS]
COUNTS = [len(s) for s in SETS]
assert 0.1 < min(map(g, XS)) and max(map(g, XS)) < 0.95 and g(0) < TS[0] and g(L) < TS[0]
assert COUNTS == [3, 4, 2], COUNTS
ALT = ("Three panels with the same wavy graph over [0, 2] and a dashed horizontal line at the heights 0.3, 0.5 and "
       "0.7. In each panel the parts of the axis where the graph is above the line are drawn thick, as 3, 4 and 2 "
       "intervals with hollow ends.")


@figure("n6-riem-slices", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def slices(*ps):
    for p, t, s in zip(ps, TS, SETS):
        p.axes(0, 2.1, 0, 1.0, xlabel="x", ylabel="", xticks=[1, 2], yticks=[t], xticklabels=["1", "2"],
               yticklabels=[f"{t}"], over=0.15)
        p.segment((0, t), (L, t), color="muted", width=0.5, dash="dashed")
        p.function(g, 0, L, n=400, color="ink", width=0.9)
        for lo, hi in s:
            p.segment((lo, 0), (hi, 0), color="accent", width=2.4)
            for e in (lo, hi):
                p.helper((e, 0), (e, t))
                p.point((e, 0), color="accent", hollow=True, r=1.5)
        p.caption = f"$\\{{g > {t}\\}}$"
