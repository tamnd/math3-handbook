"""N10, Chapter 11, fig:erg-benford. The leading digits of 2^n.

The program counts the leading decimal digits of 2^n for n = 1, ..., 1000 in exact integer arithmetic and draws
their frequencies as bars, with Benford's frequencies log10(1 + 1/d) as dots. It checks the counts 301, 176, 125,
97, 79, 69, 56, 52 and 45, which the Go package examples/N10/ergodic also gives, that every frequency is within
0.0025 of log10(1 + 1/d), and that the counts from the fractional parts of n log10 2 agree, with the fractional part
read from 40 exact digits of log10 2 (n log10 2 mod 1 is never within 10^-6 of a log10 d for 4 <= n <= 1000).
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import WIDE, figure, style

from n10tick import halo_ticks

N = 1000
COUNT = [0] * 10
p = 1
for n in range(1, N + 1):
    p *= 2
    COUNT[int(str(p)[0])] += 1
assert COUNT[1:] == [301, 176, 125, 97, 79, 69, 56, 52, 45]
FREQ = [c / N for c in COUNT]
BEN = [0.0] + [math.log10(1 + 1 / d) for d in range(1, 10)]
assert all(abs(FREQ[d] - BEN[d]) < 0.0025 for d in range(1, 10))
getcontext().prec = 50
L2 = Decimal(2).log10()
LOGS = [Decimal(d).log10() for d in range(1, 11)]
C2 = [0] * 10
for n in range(1, N + 1):
    f = (n * L2) % 1
    d = max(k for k in range(1, 10) if LOGS[k - 1] <= f + Decimal("1e-40"))
    C2[d] += 1
    if n >= 4:
        assert min(abs(f - t) for t in LOGS) > Decimal("1e-6")
assert C2 == COUNT
SY = 2.5    # the canvas stretches frequencies by SY

ALT = ("Nine grey bars for the digits 1 to 9, falling from 0.30 for the digit 1 to 0.045 for the digit 9, with a "
       "dot in the accent on top of each bar at Benford's frequency; the dots sit on the tops of the bars.")


@figure("n10-erg-benford", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def benford(c):
    c.view(0.2, 10.0, -0.12, SY * 0.34 + 0.05)
    c.axes(0.4, 9.6, 0, SY * 0.32, xlabel="d", ylabel="", xticks=list(range(1, 10)),
           yticks=[SY * 0.1, SY * 0.2, SY * 0.3], yticklabels=["0.1", "0.2", "0.3"], origin=(0.4, 0), zero="",
           over=0.2)
    for d in range(1, 10):
        c.path([(d - 0.32, 0), (d + 0.32, 0), (d + 0.32, SY * FREQ[d]), (d - 0.32, SY * FREQ[d])], color="muted",
               closed=True, width=style.CTRL, fill="light")
        c.point((d, SY * BEN[d]), color="accent", r=1.9)
    halo_ticks(c)
