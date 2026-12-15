"""T1, Chapter 10, fig:cheb-reciprocals. The sum of 1/p over the primes p <= x against log log x.

The x-axis is log_10 x from 1 to 6. The staircase is the sum of 1/p over p <= x; the lower dashed curve is
log log x - 1, the bound proved in the text, and the solid curve is log log x + M with Mertens's constant
M = 0.2615. The program sieves to 10^6 and checks that the sum is 2.8873 at x = 10^6 and that the difference from
log log x lies between 0.2615 and 0.41 for 10 <= x <= 10^6.
"""

import math

from mhb.figlib import FULL, figure

N = 10 ** 6
SIEVE = bytearray([1]) * (N + 1)
SIEVE[0] = SIEVE[1] = 0
for i in range(2, 1001):
    if SIEVE[i]:
        SIEVE[i * i::i] = bytearray(len(SIEVE[i * i::i]))
PRIMES = [p for p in range(N + 1) if SIEVE[p]]
M = 0.2615
S, run = [], 0.0
for p in PRIMES:
    run += 1 / p
    S.append((p, run))
assert abs(run - 2.8873) < 1e-4
for p, s in S:
    if p >= 10:
        d = s - math.log(math.log(p))
        assert M - 1e-4 < d < 0.41

ALT = ("For log10 x from 1 to 6, the sum of 1/p over primes up to x rises from about 1.2 to about 2.89. Just below "
       "it runs the curve log log x plus 0.2615, almost on top of it for large x, and well below runs the dashed "
       "curve log log x minus 1.")


@figure("t1-cheb-reciprocals", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(1, 6.1, 0, 3.2, xlabel=r"\log_{10} x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3],
           over=0.15, origin=(1, 0), zero="")
    pts = [(math.log10(p), s) for p, s in S if p >= 10]
    step = []
    for (x0, s0), (x1, _) in zip(pts, pts[1:] + [(6.0, 0)]):
        if x0 < 4 or not step or x0 - step[-1][0] > 0.004:
            step += [(x0, s0), (x1, s0)]
    c.path(step, color="ink", width=0.8)
    xs = [1 + 5 * i / 200 for i in range(201)]
    ll = [(x, math.log(x * math.log(10))) for x in xs]
    c.curve([(x, y + M) for x, y in ll], color="series2", width=0.7)
    c.curve([(x, y - 1) for x, y in ll if y >= 1], color="series1", width=0.7, dash="dashed")
    c.label((6, S[-1][1]), r"\sum_{p \le x} 1/p", pos="above left", size="scriptsize")
    c.label((6, ll[-1][1] + M), r"\log\log x + M", pos="below right", size="scriptsize", color="series2")
    c.label((6, ll[-1][1] - 1), r"\log\log x - 1", pos="right", size="scriptsize", color="series1")
