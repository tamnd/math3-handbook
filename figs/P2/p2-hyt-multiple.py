"""P2, Chapter 6, fig:hyt-multiple (08-hyt-duality.md). Ten sorted p-values with the Bonferroni and Holm thresholds.

The p-values are those of ex:hyt-ten-p-values. On a log10 scale, the Bonferroni threshold is the line alpha/m = 0.005
and the Holm thresholds alpha/(m - k + 1) rise from 0.005 to 0.05 in steps. The program asserts that Bonferroni
rejects 2 hypotheses and Holm 3.
"""

import math

from mhb.figlib import FULL, figure, style

P = [0.001, 0.004, 0.006, 0.009, 0.020, 0.041, 0.12, 0.27, 0.48, 0.81]
M, A = len(P), 0.05
BONF = sum(p <= A / M for p in P)
HOLM = 0
for k, p in enumerate(P):
    if p > A / (M - k):
        break
    HOLM += 1
assert (BONF, HOLM) == (2, 3)

ALT = ("Ten points, the sorted p-values on a logarithmic scale against their rank 1 to 10. A flat dashed line at 0.005 "
       "is the Bonferroni threshold; a rising staircase from 0.005 to 0.05 is the Holm threshold. The first three "
       "points lie below the staircase and are marked; the fourth lies above it.")


@figure("p2-hyt-multiple", size=(FULL, 2.1), aspect="auto", alt=ALT)
def multiple(a):
    a.axes(0, 10.5, -3.3, 0, xlabel="k", ylabel="", xticks=list(range(1, 11)), yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(0, -3.3), zero="", over=0.25)
    lb = math.log10(A / M)
    a.segment((0.5, lb), (10.5, lb), color="muted", width=style.CONSTR, dash="dashed")
    steps = []
    for k in range(M):
        y = math.log10(A / (M - k))
        steps += [(k + 0.5, y), (k + 1.5, y)]
    a.path(steps, color="ink", width=style.VECTOR)
    for k, p in enumerate(P):
        a.point((k + 1, math.log10(p)), color="accent" if k < HOLM else "ink", r=2.0)
    a.label((10.5, math.log10(A)), r"\text{Holm}", pos="above left", size="footnotesize")
    a.label((10.5, lb), r"\text{Bonferroni}", pos="below left", size="footnotesize", color="muted")
