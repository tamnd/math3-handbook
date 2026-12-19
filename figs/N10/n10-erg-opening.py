"""N10, Chapter 11, fig:erg-opening. Birkhoff averages of g(x) = cos 2 pi x along three orbits.

The averages A_n = (1/n) sum_{k<n} g(f^k(x)) are plotted against log10 n for n = 1, ..., 10^4, along the rotation
by the golden number alpha = (sqrt 5 - 1)/2 from x = 0, along the doubling map from x = sqrt 2 - 1, and along the
logistic map L(x) = 4x(1 - x) from x = 0.3. The doubling orbit is exact: x is kept as the first 10^4 + 64 binary
digits of sqrt 2 - 1 (from an integer square root), and D^k(x) is read off the binary digits from place k + 1 on.
The logistic orbit is computed in floating point. The program checks that the rotation averages obey
|A_n| <= 1/(n sin(pi alpha)) (the bound of the text), that the doubling averages are below 0.035 in size from
n = 1000 on and 0.0103 at n = 10^4, and that the logistic average at n = 10^4 is 0.3010, near the limit -J_0(pi) = 0.30424 of
prop:erg-logistic-density, which the dashed line marks.
"""

import math

from mhb.figlib import WIDE, figure, style

from ergkit import GOLDEN, averages, logistic_orbit
from n10tick import halo_ticks

N = 10000
NS = sorted({max(1, round(10 ** (k / 40))) for k in range(161)})
assert NS[0] == 1 and NS[-1] == N


def g(x):
    return math.cos(2 * math.pi * x)


ROT = averages([g((k * GOLDEN) % 1) for k in range(N)], NS)
for n, a in zip(NS, ROT):
    assert abs(a) <= 1 / (n * math.sin(math.pi * GOLDEN)) + 1e-12

B = N + 64
S = math.isqrt(2 << (2 * B)) - (1 << B)            # floor((sqrt 2 - 1) 2^B)
DBL = averages([g(((S << k) & ((1 << B) - 1)) / 2 ** B) for k in range(N)], NS)
assert all(abs(a) < 0.035 for n, a in zip(NS, DBL) if n >= 1000) and abs(DBL[-1] - 0.0103) < 5e-5

LOG = averages([g(x) for x in logistic_orbit(0.3, N)], NS)
LIM = -math.fsum((-1) ** k * (math.pi / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(40))   # -J_0(pi)
assert abs(LIM - 0.30424) < 5e-6 and abs(LOG[-1] - 0.3010) < 5e-5

SX = 1.0    # one unit of log10 n
ALT = ("Three curves of averages against n from 1 to 10 thousand on a logarithmic scale. The rotation curve in the accent "
       "starts at 1 and settles at 0 quickly. The doubling curve, dotted, wanders and settles slowly near 0. The "
       "logistic curve, in black, settles near a dashed horizontal line at 0.304.")


@figure("n10-erg-opening", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.35, 4.9, -1.12, 1.2)
    c.axes(0, 4, -1.0, 1.0, xlabel="n", ylabel="A_n", xticks=[1, 2, 3, 4],
           xticklabels=["10", "10^2", "10^3", "10^4"], yticks=[-1, -0.5, 0.5, 1],
           yticklabels=["-1", "-0.5", "0.5", "1"], origin=(0, 0), zero="1", over=0.35)
    c.segment((0, LIM), (4, LIM), color="muted", dash="dashed", width=style.CTRL)
    xs = [math.log10(n) for n in NS]
    c.curve(list(zip(xs, ROT)), color="accent", width=style.CURVE)
    c.curve(list(zip(xs, DBL)), color="ink", width=style.VECTOR, dash="dotted")
    c.curve(list(zip(xs, LOG)), color="ink", width=style.VECTOR)
    c.text((4.05, LIM + 0.1), "logistic", pos="right", size="small")
    c.text((0.75, -0.72), "doubling", pos="right", size="small")
    c.text((0.55, 0.62), "rotation", pos="right", size="small", color="accent")
    c.label((0, 0), "1", pos="below", size="footnotesize", gap=2.6)
    halo_ticks(c)
