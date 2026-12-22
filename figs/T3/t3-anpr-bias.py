"""T3, Chapter 5, fig:anpr-bias. The difference pi(x; 4, 3) - pi(x; 4, 1) over sqrt(x)/log x, for x up to one million.

The program checks that the mean of the curve over log x, for x from 100 to one million, is between 0.7 and 1.3, and that the
curve is above 0 for more than 95 percent of this range."""

from math import log, log10, sqrt

from _anpt import primes
from mhb.figlib import FULL, figure

N, M = 10 ** 6, 720
GRID = [10 ** (1 + 5 * k / M) for k in range(M + 1)]
diff, i, LINE = 0, 0, []
for p in primes(N)[1:] + [N + 1]:
    while i <= M and GRID[i] < p - 1e-6:
        x = GRID[i]
        LINE.append((log10(x), diff * log(x) / sqrt(x)))
        i += 1
    diff += 1 if p % 4 == 3 else -1
TAIL = [y for u, y in LINE if u >= 2]
MEAN, SHARE = sum(TAIL) / len(TAIL), sum(y > 0 for y in TAIL) / len(TAIL)
print(MEAN, SHARE, min(y for _, y in LINE), max(y for _, y in LINE), len(LINE))
assert len(LINE) == M + 1 and 0.7 < MEAN < 1.3 and SHARE > 0.95
ALT = ("A ragged curve over a logarithmic axis for x from 10 to one million. It moves up and down around the dashed line at the height "
       "1, between about 0 and %.1f, with no trend up or down, and it goes below the axis only for short moments."
       % max(TAIL))


@figure("t3-anpr-bias", size=(FULL * 0.95, 2.3), aspect="auto", alt=ALT)
def bias(c):
    top = 2.5
    c.axes(1, 6, -0.5, top, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], xticklabels=["10"] + [f"10^{k}" for k in range(2, 7)],
           yticks=[-0.5, 0, 0.5, 1, 1.5, 2, 2.5], origin=(1, -0.5), over=0.12, zero="")
    c.construction((1, 0), (6, 0))
    c.segment((1, 1), (6, 1), color="ink", width=0.8, dash="dashed")
    c.curve(LINE, color="accent", width=0.8)
