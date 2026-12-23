"""T3, Chapter 5, fig:anpr-mertens. The sum of (log p)/p over the primes up to x in the classes 1 and 3 modulo 4.

The program checks that the two sums differ from a line of slope 1/2 in log x by less than 0.05 for x >= 1000."""

from math import log, log10

from _anpt import primes
from mhb.figlib import FULL, figure

N, GRID = 10 ** 6, [10 ** (k / 60) for k in range(0, 361)]
total, points, i = {1: 0.0, 3: 0.0}, {1: [], 3: []}, 0
for p in primes(N) + [N + 1]:
    while i < len(GRID) and GRID[i] < p - 1e-6:
        for a in total:
            points[a].append((log10(GRID[i]), total[a]))
        i += 1
    if p > N:
        break
    if p > 2:
        total[p % 4] += log(p) / p
assert i == len(GRID)
SHIFT = {a: total[a] - 0.5 * log(N) for a in total}
WORST = {a: max(abs(y - 0.5 * u * log(10) - SHIFT[a]) for u, y in points[a] if u >= 3) for a in total}
print(total, SHIFT, WORST)
assert max(WORST.values()) < 0.05
ALT = ("Two step curves over a logarithmic axis for x from 1 to one million. The dashed curve of the class 3 is above the solid "
       "curve of the class 1 all the way, with a distance of about %.2f at the end. Each curve follows its own dotted line, and "
       "the two dotted lines are parallel. The heights at the end are %.2f and %.2f."
       % (total[3] - total[1], total[1], total[3]))


@figure("t3-anpr-mertens", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def mertens(c):
    c.axes(0, 6, 0, 7, xlabel="x", ylabel="", xticks=[0, 1, 2, 3, 4, 5, 6], xticklabels=["1", "10"] + [f"10^{k}" for k in range(2, 7)],
           yticks=[0, 2, 4, 6], over=0.25, zero="")
    for a, color, dash in ((1, "series1", "solid"), (3, "series2", "dashed")):
        u0 = max(0.0, -SHIFT[a] / (0.5 * log(10)))
        c.curve([(u0, 0.5 * u0 * log(10) + SHIFT[a]), (6, total[a])], color="ink", dash="dotted", width=0.8)
        c.curve(points[a], color=color, dash=dash, width=1.1)
        c.label((6.05, total[a]), str(a), pos="right", color=color, size="small")
