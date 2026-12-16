"""D2, Chapter 7, fig:smb-compositions. The 8 compositions of 4 as a bar of 4 boxes cut into pieces.

The method: the program lists the subsets of the 3 gaps between the boxes, cuts the bar at the chosen gaps, and reads
the lengths of the pieces as the parts. It checks that the 8 lists are the compositions of 4 (sequences of positive
integers with the sum 4), all different, and that exactly binom(3, k - 1) of them have k parts. The parts take the
colours series1, series2, ... from left to right.
"""

from itertools import combinations, product
from math import comb

from mhb.figlib import FULL, figure, style

COMPS = []
for k in range(4):
    for cuts in combinations(range(1, 4), k):
        ends = [0, *cuts, 4]
        COMPS.append([ends[i + 1] - ends[i] for i in range(len(ends) - 1)])
brute = [list(w) for n in range(1, 5) for w in product(range(1, 5), repeat=n) if sum(w) == 4]
assert sorted(COMPS) == sorted(brute) and len(COMPS) == 8
assert all(sum(1 for w in COMPS if len(w) == k) == comb(3, k - 1) for k in range(1, 5))

ALT = ("Eight bars, each of four unit boxes, in two columns of four. Each bar is cut into pieces with their own "
       "colours, and the composition is written beside it: 4; 1+3, 2+2, 3+1; 1+1+2, 1+2+1, 2+1+1; and 1+1+1+1.")


@figure("d2-smb-compositions", size=(FULL * 0.85, 1.9), alt=ALT)
def compositions(c):
    u = 0.5
    for idx, comp in enumerate(COMPS):
        col, row = divmod(idx, 4)
        x0, y0 = col * 4.6, -row * 0.75
        x = x0
        for j, part in enumerate(comp):
            sc = f"series{j + 1}"
            c.rounded_rect(x + 0.03, y0, x + part * u - 0.03, y0 + u * 0.8, 0.06, color=sc, width=style.VECTOR,
                           fill=f"{sc}!20")
            for t in range(1, part):
                c.segment((x + t * u, y0 + 0.06), (x + t * u, y0 + u * 0.8 - 0.06), color=sc, width=style.CTRL,
                          dash="dotted")
            x += part * u
        c.label((x0 + 4 * u + 0.25, y0 + 0.2), " + ".join(map(str, comp)), pos="right", size="footnotesize")
