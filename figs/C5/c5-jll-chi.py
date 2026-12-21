"""C5, Chapter 10, fig:jll-chi. For Q chi-squared with k degrees of freedom, the exact probability
P(|Q/k - 1| >= eps) for even k from 2 to 400, against the bound 2 exp(-k (eps^2/2 - eps^3/3)/2) of Section 10.3,
for eps = 0.25 and eps = 0.5, on a logarithmic scale. The exact tails are Poisson sums (sketch.ChiTail). The program
checks the values at k = 100 of the text, the values at k = 10, 50 and 200 of the table, and that each tail lies
below its bound."""

import math

from _jll import chi_tail, tail_bound
from mhb.figlib import FULL, figure

KS = list(range(2, 401, 2))
T = {e: [chi_tail(k, e) for k in KS] for e in (0.25, 0.5)}
B = {e: [tail_bound(k, e) for k in KS] for e in (0.25, 0.5)}
assert all(t < b for e in T for t, b in zip(T[e], B[e]))
assert [float(f"{chi_tail(100, 0.5):.3g}"), round(tail_bound(100, 0.5), 4)] == [9.11e-4, 0.031]
assert [round(chi_tail(100, 0.25), 4), round(tail_bound(100, 0.25), 3)] == [0.0752, 0.544]
assert [round(chi_tail(10, 0.5), 3), round(tail_bound(10, 0.5), 3)] == [0.241, 1.318]
assert [round(chi_tail(50, 0.5), 4), round(tail_bound(50, 0.5), 3)] == [0.0138, 0.249]
assert [float(f"{chi_tail(200, 0.5):.2g}"), float(f"{tail_bound(200, 0.5):.2g}")] == [5.9e-6, 4.8e-4]
assert min(T[0.5]) > 1e-10

ALT = ("A plot against k from 2 to 400 on a logarithmic scale from 1e-10 to 2. For eps = 0.25 the exact tail, a "
       "solid line, falls from about 0.8 to about 0.0005, under its dashed bound, which falls from 1.9 to about "
       "0.01. For eps = 0.5 the solid line falls from about 0.6 to about 3e-10 and its dashed bound from 1.8 to "
       "about 1e-7. On the log scale each bound is close to a straight line, steeper for the larger eps.")


def y(v):
    return math.log10(v)


@figure("c5-jll-chi", size=(FULL, 2.3), aspect="auto", alt=ALT)
def chi(c):
    c.axes(0, 410, -10, y(2), xlabel="k", ylabel="", xticks=[100, 200, 300, 400], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=[r"10^{-10}", r"10^{-8}", r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"], origin=(0, -10),
           zero="", over=0.15)
    for e, col in ((0.25, "series1"), (0.5, "series2")):
        c.path([(k, y(t)) for k, t in zip(KS, T[e])], color=col, width=0.9)
        c.path([(k, y(b)) for k, b in zip(KS, B[e])], color=col, width=0.8, dash="dashed")
    c.label((300, y(tail_bound(300, 0.25))), r"\varepsilon = 0.25", pos="above", color="series1", size="scriptsize")
    c.label((300, y(chi_tail(300, 0.5))), r"\varepsilon = 0.5", pos="below left", color="series2",
            size="scriptsize")
