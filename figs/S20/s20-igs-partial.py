"""S20, Chapter 11, fig:igs-partial (01-igs-formula.md).

Three panels with the partial sums S_1 to S_8 of 1 + r + r^2 + ... as dots, for r = 1/2, r = -1/2 and r = -1. The
dashed lines mark the sums 2 and 2/3 from a/(1 - r). The asserts check each partial sum against the formula
(1 - r^n)/(1 - r) and the gap S - S_n against r^n/(1 - r).
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

N = 8
CASES = [Q(1, 2), Q(-1, 2), Q(-1)]
SUMS = {}
for r in CASES:
    s = [sum(r ** k for k in range(n)) for n in range(1, N + 1)]
    assert s == [(1 - r ** n) / (1 - r) for n in range(1, N + 1)]
    SUMS[r] = s
for r in CASES[:2]:
    assert all(1 / (1 - r) - SUMS[r][n - 1] == r ** n / (1 - r) for n in range(1, N + 1))
assert SUMS[Q(-1)] == [1, 0, 1, 0, 1, 0, 1, 0]


@figure("s20-igs-partial", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt="Three dot plots of partial sums for n from 1 to 8. Left, ratio one half: the dots climb 1, 1.5, 1.75 and so on towards a dashed line at 2. Middle, ratio minus one half: the dots jump above and below a dashed line at two thirds, closer each time. Right, ratio minus one: the dots go 1, 0, 1, 0 and never settle.")
def partial(c1, c2, c3):
    specs = ((c1, Q(1, 2), 2.2, [0.5, 1, 1.5, 2], ["0.5", "1", "1.5", "2"], 2, r"r = \tfrac12"),
             (c2, Q(-1, 2), 1.1, [0.25, 0.5, 0.75, 1], ["0.25", "0.5", "0.75", "1"], 2 / 3, r"r = -\tfrac12"),
             (c3, Q(-1), 1.1, [0.5, 1], ["0.5", "1"], None, r"r = -1"))
    for c, r, top, ticks, tl, lim, title in specs:
        c.axes(0, N + 0.6, 0, top, xlabel="n", ylabel="S_n", xticks=[2, 4, 6, 8], yticks=ticks, yticklabels=tl)
        if lim is not None:
            c.path([(0, lim), (N + 0.6, lim)], color="muted", dash="dashed", width=0.8)
        pts = [(n, float(v)) for n, v in enumerate(SUMS[r], start=1)]
        c.path(pts, color="light", width=0.5)
        for p in pts:
            c.point(p, color="accent")
        c.label(((N + 0.6) / 2, top * 1.17), title, pos="center", size="small")
