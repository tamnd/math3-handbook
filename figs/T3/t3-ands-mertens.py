"""T3, Chapter 1, fig:ands-mertens. The sum of 1/p over p at most x minus log log x, for x from 2 to 10^6.

The program checks three values of the table in the text and that all values lie above B."""

import math

from _ands import B, primes
from mhb.figlib import FULL, figure

PS = primes(10 ** 6)
assert len(PS) == 78498
PTS, S, seen = [], 0.0, {}
low = 9.0
for i, p in enumerate(PS):
    before = S - math.log(math.log(p))
    S += 1 / p
    after = S - math.log(math.log(p))
    end = PS[i + 1] if i + 1 < len(PS) else 10 ** 6
    for x in (100, 1000, 10 ** 6):
        if p <= x and (i + 1 == len(PS) or PS[i + 1] > x):
            seen[x] = S - math.log(math.log(x))
    low = min(low, S - math.log(math.log(end)))
    if p < 150:
        if i:
            PTS.append((math.log10(p), before))
        PTS.append((math.log10(p), after))
        for k in range(1, 8 if p < 60 else 1):
            x = p + (end - p) * k / 8
            PTS.append((math.log10(x), S - math.log(math.log(x))))
    elif math.log10(p) > PTS[-1][0] + 0.02:  # a jump is thinner than the line here: draw its middle
        PTS.append((math.log10(p), (before + after) / 2))
PTS.append((6, S - math.log(math.log(10 ** 6))))
assert abs(seen[100] - 0.27564) < 5e-6 and abs(seen[1000] - 0.26544) < 5e-6 and abs(seen[10 ** 6] - 0.26154) < 5e-6
assert low > B
assert sum(1 for x, _ in PTS if x < math.log10(60)) > 7 * 17  # the curve between the small primes
TOP = max(y for _, y in PTS)
ALT = ("A jagged curve over a logarithmic axis from 2 to one million. It starts at 0.87 at x = 2, jumps up at each prime "
       "and falls between the primes. From x = 100 on it is close to the dashed horizontal line at 0.26149, and it stays "
       "above this line.")
assert abs(PTS[0][1] - 0.87) < 0.005


@figure("t3-ands-mertens", size=(FULL * 0.85, 2.1), aspect="auto", alt=ALT)
def mertens(c):
    c.axes(0, 6, 0, 0.9, xlabel="x", ylabel="", xticks=range(7), over=0.12, zero="",
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], yticks=[0.2, 0.4, 0.6, 0.8])
    c.segment((0, B), (6, B), color="ink", dash="dashed", width=0.7)
    c.label((5.6, B), "B", pos="below", size="footnotesize", gap=3)
    c.curve(PTS, width=0.9)
