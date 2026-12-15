"""D1, Chapter 5, fig:ie-bonferroni. The partial sums of inclusion and exclusion for the numbers up to 1000 that none
of 2, 3, 5, 7 divides.

The sums S_0 = 1000, S_0 - S_1 = -175, S_0 - S_1 + S_2 = 303, then 224 and 228 lie above and below the true count
228 in turn, as the Bonferroni inequalities say: a sum that ends with a plus sign is too large, one that ends with a
minus sign too small. The method: the program computes each S_j as the sum of floor(1000/lcm(J)) over the j-subsets J
of {2, 3, 5, 7}, forms the partial sums, counts the numbers by brute force, and checks the alternation.
"""

from itertools import combinations
from math import lcm, prod

from mhb.figlib import WIDE, figure, style

N, P = 1000, (2, 3, 5, 7)
S = [sum(N // (lcm(*J) if J else 1) for J in combinations(P, j)) for j in range(len(P) + 1)]
assert S == [1000, 1175, 478, 79, 4]
PARTIAL = [sum((-1) ** i * S[i] for i in range(t + 1)) for t in range(len(P) + 1)]
TRUE = sum(1 for m in range(1, N + 1) if all(m % p for p in P))
assert PARTIAL == [1000, -175, 303, 224, 228] and TRUE == 228 and PARTIAL[-1] == TRUE
for t, v in enumerate(PARTIAL):
    assert (v >= TRUE) if t % 2 == 0 else (v <= TRUE)
assert prod(P) == 210

ALT = ("Five points at t = 0 to 4 for the partial sums 1000, -175, 303, 224 and 228, joined by thin lines, around a "
       "dashed level line at the true count 228. The points at even t lie on or above the line, those at odd t on "
       "or below it.")

YS = 1 / 1000      # the scale of the counts


@figure("d1-bonferroni-bounds", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def bounds(c):
    c.axes(0, 4.6, -0.3, 1.1, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5], yticklabels=["500"])
    c.segment((0, TRUE * YS), (4.4, TRUE * YS), color="muted", width=style.CTRL, dash="dashed")
    c.label((4.4, TRUE * YS), "228", pos="right", size="footnotesize")
    pts = [(t, v * YS) for t, v in enumerate(PARTIAL)]
    c.polyline(pts, color="accent", width=style.CTRL)
    for t, p in enumerate(pts):
        c.point(p, color="accent", r=1.6, hollow=t % 2 == 1)
        if t == 4:
            continue
        c.label(p, str(PARTIAL[t]), pos="right" if t in (0, 1) else ("above" if t % 2 == 0 else "below"),
                size="footnotesize")
