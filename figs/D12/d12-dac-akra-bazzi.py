"""D12, Chapter 3, fig:dac-akra-bazzi. The function S(p) = sum a_i b_i^p for three recurrences.

The curves are S(p) = (1/5)^p + (7/10)^p for T(n/5) + T(7n/10) + n, S(p) = (1/3)^p + (2/3)^p for
T(n/3) + T(2n/3) + n, and S(p) = 3 (1/2)^p for 3T(n/2) + n. Each one falls, and it crosses the level 1 at the exponent
p of the recurrence. The method: the program finds each p by bisection on [0, 3] and checks that p = 0.8398 to four
places for the first, p = 1 for the second and p = log2 3 for the third, and that each S is decreasing.
"""

import math

from mhb.figlib import FULL, figure, style

RECS = [
    ([(1, 1 / 5), (1, 7 / 10)], r"\tfrac15, \tfrac{7}{10}"),
    ([(1, 1 / 3), (1, 2 / 3)], r"\tfrac13, \tfrac23"),
    ([(3, 1 / 2)], r"3 \times \tfrac12"),
]


def S(terms, p):
    return sum(a * b ** p for a, b in terms)


def root(terms):
    lo, hi = 0.0, 3.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if S(terms, mid) > 1:
            lo = mid
        else:
            hi = mid
    return lo


PS = [root(t) for t, _ in RECS]
assert round(PS[0], 4) == 0.8398, PS[0]
assert abs(PS[1] - 1) < 1e-12 and abs(PS[2] - math.log2(3)) < 1e-12
for t, _ in RECS:
    assert all(S(t, k / 10) > S(t, (k + 1) / 10) for k in range(30))

ALT = ("A plot of three falling curves against p from 0 to 2.5, with a dashed horizontal line at height 1. The "
       "curve for the sizes 1/5 and 7/10 starts at 2 and crosses the line at p about 0.84. The curve for 1/3 and 2/3 "
       "starts at 2 and crosses at p = 1. The curve for three parts of size 1/2 starts at 3 and crosses at p = log2 3, "
       "about 1.58. Short vertical lines mark the three crossings on the p axis.")


@figure("d12-dac-akra-bazzi", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def akra(c):
    c.axes(0, 2.5, 0, 3.1, xlabel="p", ylabel="", xticks=[0, 0.5, 1, 1.5, 2, 2.5],
           xticklabels=["0", "0.5", "1", "1.5", "2", "2.5"], yticks=[1, 2, 3], grid=False)
    c.segment((0, 1), (2.5, 1), color="muted", width=style.CTRL, dash="dashed")
    colors = ["ink", "accent", "ink"]
    dashes = ["solid", "solid", "dashed"]
    for (t, name), p, col, dash in zip(RECS, PS, colors, dashes):
        c.curve([(k / 100, S(t, k / 100)) for k in range(251)], color=col, dash=dash, width=style.VECTOR)
        c.segment((p, 0), (p, 1), color="muted", width=style.CTRL, dash="dotted")
        c.point((p, 1), color=col, r=1.9)
    c.label((0.84, 1), r"p \approx 0.84", pos="below left", size="footnotesize", gap=3)
    c.label((1.0, 1), r"p = 1", pos="above right", size="footnotesize", color="accent", gap=3)
    c.label((PS[2], 1), r"p = \log_2 3", pos="above right", size="footnotesize", gap=3)
    c.label((0.32, S(RECS[2][0], 0.32)), RECS[2][1], pos="right", size="footnotesize", gap=4)
    c.label((0.3, S(RECS[1][0], 0.3)), RECS[1][1], pos="above right", size="footnotesize", color="accent", gap=2)
    c.label((0.25, S(RECS[0][0], 0.25)), RECS[0][1], pos="below left", size="footnotesize", gap=2)
    c.label((0, 3.45), r"\textstyle\sum a_i b_i^{\,p}", pos="right", size="footnotesize", gap=4)
