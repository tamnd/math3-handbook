"""T3, Chapter 11, fig:anbv-sum. The sum of the largest errors for q <= Q, divided by pi(x).

The program checks the places 10, 54 and 198 where the sums pass a tenth of pi(x), and the share 0.3505 at Q = 1000."""

from itertools import accumulate

from _anbv import errors, primes_with_ones
from mhb.figlib import FULL, figure

CURVES = []
for k in (4, 5, 6):
    s = primes_with_ones(10 ** k)
    CURVES.append([v / len(s[0]) for v in accumulate(errors(s, 1000)[1])])
REACH = [sum(v <= 0.1 for v in c) for c in CURVES]
assert REACH == [10, 54, 198] and abs(CURVES[2][-1] - 0.3505) < 1e-4
ALT = ("Three rising curves for Q up to 1000. The dotted curve for x = 10^4 is the steepest and leaves the picture at 0.6 near "
       "Q = %d. The dashed curve for 10^5 leaves it near Q = %d. The solid curve for 10^6 ends at 0.35. A thin horizontal line "
       "at 0.1 meets them at Q = 10, 54 and 198." % tuple(sum(v <= 0.6 for v in c) for c in CURVES[:2]))


@figure("t3-anbv-sum", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def total(c):
    c.axes(0, 1000, 0, 600, xlabel="Q", ylabel="", xticks=[200, 400, 600, 800, 1000], yticks=[100, 200, 300, 400, 500, 600],
           yticklabels=["0.%d" % k for k in range(1, 7)], origin=(0, 0), over=30, zero="0")
    c.segment((0, 100), (1000, 100), color="muted", width=0.6)
    for v, color, dash, name, at, pos in ((CURVES[0], "series3", "dotted", "x = 10^4", 90, "right"),
                                          (CURVES[1], "series2", "dashed", "x = 10^5", 380, "below right"),
                                          (CURVES[2], "series1", "solid", "x = 10^6", 760, "below right")):
        pts = [(0, 0)] + [(q, 1000 * s) for q, s in enumerate(v, 1) if s <= 0.6 and (q % 5 == 0 or q < 20)]
        c.curve(pts, color=color, dash=dash, width=1.6 if dash == "dotted" else 1.2)
        c.label((at, 1000 * v[at - 1]), name, pos=pos, size="small", color=color, gap=5)
