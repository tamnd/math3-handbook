"""N6, Chapter 1, fig:riem-lebesgue-sum. A Lebesgue sum, as bars and as slabs.

The function f(x) = 0.5 + 0.25 sin(2 pi x) + 0.17 sin(6 pi x + 1/2) of the opening figure, with the levels
y_k = k/10 for k = 0, ..., 9.
(a) Over each set E_k = {y_(k-1) <= f < y_k} stands a bar of height y_(k-1). The bars over E_7 = {0.6 <= f < 0.7}
are in the accent, and E_7 is marked on the axis.
(b) The same area as horizontal slabs: the slab from y_(j-1) to y_j over the set {f >= y_j}. The slab over
{f >= 0.7} is in the accent.

The program finds the sets from 20000 sample points as unions of intervals, and checks that the two sums agree:
sum_k y_(k-1) |E_k| = sum_j (y_j - y_(j-1)) |{f >= y_j}|. The integral of f is 1/2, since both sines integrate
to 0 over [0, 1], and the lower Lebesgue sum lies below it by less than the step 0.1.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 + 0.25 * math.sin(2 * math.pi * x) + 0.17 * math.sin(6 * math.pi * x + 0.5)


N = 20000
XS = [(j + 0.5) / N for j in range(N)]
LEV = [k / 10 for k in range(11)]


def where(test):
    out, start = [], None
    for j, x in enumerate(XS):
        inside = test(f(x))
        if inside and start is None:
            start = j / N
        if not inside and start is not None:
            out.append((start, j / N))
            start = None
    if start is not None:
        out.append((start, 1.0))
    return out


def size(s):
    return sum(b - a for a, b in s)


E = {k: where(lambda v, k=k: LEV[k - 1] <= v < LEV[k]) for k in range(1, 11)}
UP = {j: where(lambda v, j=j: v >= LEV[j]) for j in range(1, 11)}
BARS = sum(LEV[k - 1] * size(E[k]) for k in E)
SLABS = sum((LEV[j] - LEV[j - 1]) * size(UP[j]) for j in UP)
assert abs(BARS - SLABS) < 1e-9 and abs(size([p for k in E for p in E[k]]) - 1) < 1e-9
HI = 7
assert len(E[HI]) == 4 and abs(BARS - 0.45) < 1e-3
ALT = ("Two panels with the same wavy graph above [0, 1]. Left: grey bars of many widths, each bar as high as the "
       "level just below the graph; the bars between the levels 0.6 and 0.7 are dark, and their bases are marked "
       "on the axis. Right: the same area as horizontal slabs of height 0.1 stacked under the graph; one slab at "
       "the height 0.6 to 0.7 is dark.")


@figure("n6-riem-lebesgue-sum", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def lebesgue_sum(a, b):
    for p in (a, b):
        p.axes(0, 1.08, 0, 1.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.6, 0.7],
               xticklabels=[r"\tfrac12", "1"], yticklabels=[r"y_6", r"y_7"])
        for y in LEV[1:10]:
            p.segment((0, y), (1.0, y), color="light", width=0.4, dash="dashed")
    for k, pieces in E.items():
        y = LEV[k - 1]
        col = "accent" if k == HI else "muted"
        for lo, hi in pieces:
            a.region([(lo, 0), (hi, 0), (hi, y), (lo, y)], color=col, edge=col, width=0.3,
                     k=0.55 if k == HI else 0.8)
    for lo, hi in E[HI]:
        a.segment((lo, 0), (hi, 0), color="accent", width=2.6)
    a.function(f, 0, 1, n=300, color="ink", width=1.0)
    a.caption = r"bars $y_{k-1} |E_k|$"
    for j, pieces in UP.items():
        y0, y1 = LEV[j - 1], LEV[j]
        col = "accent" if j == HI else "muted"
        for lo, hi in pieces:
            b.region([(lo, y0), (hi, y0), (hi, y1), (lo, y1)], color=col, edge=col, width=0.3,
                     k=0.55 if j == HI else 0.8)
    b.function(f, 0, 1, n=300, color="ink", width=1.0)
    b.caption = r"slabs $(y_j - y_{j-1}) |\{f \ge y_j\}|$"
