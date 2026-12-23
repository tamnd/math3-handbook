"""T3, Chapter 11, fig:anbv-bdh. The sum of the squares of psi(x; q, a) - x/phi(q) for q <= Q against Q x log x.

The program checks the quotients 0.0744, 0.1361 and 0.2078 for x = 10^6 and Q = 100, 316 and 1000, and that every sum lies
below its line."""

from itertools import accumulate
from math import log, log10

from _anbv import errors, prime_powers
from mhb.figlib import FULL, figure

X = (4, 5, 6)
SUMS = {k: list(accumulate(errors(prime_powers(10 ** k), 1000)[2])) for k in X}
LINE = {k: 10 ** k * k * log(10) for k in X}
for Q, v in ((100, 0.0744), (316, 0.1361), (1000, 0.2078)):
    assert abs(SUMS[6][Q - 1] / (Q * LINE[6]) - v) < 6e-5
assert all(s < q * LINE[k] for k in X for q, s in enumerate(SUMS[k], 1))
print({k: (SUMS[k][0], SUMS[k][-1]) for k in X})
ALT = ("Logarithmic axes, Q from 1 to 1000. Three thin parallel lines rise by three powers of ten. Below each of them runs a "
       "steeper curve, dotted for x = 10^4, dashed for 10^5 and solid for 10^6. The curves start two or three powers of ten below "
       "their lines and end less than one power of ten below them.")


@figure("t3-anbv-bdh", size=(FULL * 0.85, 3.0), aspect="auto", alt=ALT)
def squares(c):
    c.axes(0, 3, 2, 10.5, xlabel="Q", ylabel="", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"], yticks=[2, 4, 6, 8, 10],
           yticklabels=["10^{%d}" % k for k in (2, 4, 6, 8, 10)], origin=(0, 2), over=0.12, zero="")
    places = [10 ** (j / 60) for j in range(181)]
    qs = sorted({round(q) for q in places})
    for k, color, dash in ((6, "series1", "solid"), (5, "series2", "dashed"), (4, "series3", "dotted")):
        c.segment((0, log10(LINE[k])), (3, 3 + log10(LINE[k])), color=color, width=0.4)
        c.curve([(log10(q), log10(SUMS[k][q - 1])) for q in qs], color=color, dash=dash, width=1.6 if k == 4 else 1.2)
        c.label((3, log10(SUMS[k][-1])), "x = 10^{%d}" % k, pos="right", size="small", color=color, gap=5)
