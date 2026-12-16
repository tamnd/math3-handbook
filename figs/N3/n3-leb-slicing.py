"""N3, Chapter 13, fig:leb-slicing.

The function f(x) = 0.5 + 0.35 sin(2 pi x) + 0.1 sin(6 pi x) on [0, 1], with the integral 1/2.
(a) Riemann: eight equal pieces of the domain, each with a bar as high as f at the midpoint; the sum is 0.5.
(b) Lebesgue: the levels y_0 = 0.1, 0.2, ..., 0.9 cut the range, and the set E_i where y_(i-1) <= f < y_i carries a
bar of height y_(i-1). The sum of y_(i-1) times the length of E_i is 0.45. The set E_8 = {0.8 <= f < 0.9} is a union
of two intervals; its bars are in the second colour and its base is marked on the axis.

The method: the program finds the sets E_i from 8000 sample points as unions of intervals, checks that they cover
[0, 1], checks the two sums, and checks that E_8 has two pieces.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 + 0.35 * math.sin(2 * math.pi * x) + 0.1 * math.sin(6 * math.pi * x)


N = 8000
XS = [(j + 0.5) / N for j in range(N)]
LEV = [round(0.1 * i, 10) for i in range(1, 10)]
assert LEV[0] < min(map(f, XS)) and max(map(f, XS)) < LEV[-1]


def level_set(lo, hi):
    out, start = [], None
    for j, x in enumerate(XS):
        inside = lo <= f(x) < hi
        if inside and start is None:
            start = j / N
        if not inside and start is not None:
            out.append((start, j / N))
            start = None
    if start is not None:
        out.append((start, 1.0))
    return out


E = [level_set(LEV[i - 1], LEV[i]) for i in range(1, len(LEV))]
assert abs(sum(b - a for s in E for a, b in s) - 1) < 1e-9
LSUM = sum(LEV[i - 1] * sum(b - a for a, b in E[i - 1]) for i in range(1, len(LEV)))
RSUM = sum(f((k + 0.5) / 8) for k in range(8)) / 8
assert abs(RSUM - 0.5) < 1e-9 and abs(LSUM - 0.45) < 0.002
MARK = 8
assert LEV[MARK - 1] == 0.8 and len(E[MARK - 1]) == 2
ALT = ("Two panels with the same wavy graph above [0, 1]. Left: eight bars of equal width, each as high as the "
       "graph at the middle of its piece. Right: dashed horizontal lines at the levels 0.1 to 0.9, and under the "
       "graph bars of many widths, each as high as the level just below the graph; the bars between the levels "
       "0.8 and 0.9 are in a second colour, and their two bases are marked on the axis.")


@figure("n3-leb-slicing", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def slicing(a, b):
    for p in (a, b):
        p.axes(0, 1.08, 0, 1.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5],
               xticklabels=[r"\tfrac12", "1"], yticklabels=[r"\tfrac12"])
    for k in range(8):
        lo, hi, v = k / 8, (k + 1) / 8, f((k + 0.5) / 8)
        a.region([(lo, 0), (hi, 0), (hi, v), (lo, v)], color="series1", edge="series1", width=0.4)
    a.function(f, 0, 1, n=200, color="ink", width=1.0)
    for y in LEV:
        b.segment((0, y), (1.0, y), color="muted", width=0.4, dash="dashed")
    for i in range(1, len(LEV)):
        col = "series2" if i == MARK else "series1"
        for lo, hi in E[i - 1]:
            y = LEV[i - 1]
            b.region([(lo, 0), (hi, 0), (hi, y), (lo, y)], color=col, edge=col, width=0.4)
    for lo, hi in E[MARK - 1]:
        b.segment((lo, 0), (hi, 0), color="series2", width=2.6)
    b.function(f, 0, 1, n=200, color="ink", width=1.0)
