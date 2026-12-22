from math import log

from _anpt import li, primes
from mhb.figlib import FULL, figure

N = 200
P = primes(N)
assert len(P) == 46
for i, p in enumerate(P):                       # the count is i just below p and i + 1 at p
    if p >= 11:
        assert li(p) > i + 1                    # li is above the count for 11 <= x <= 200
    if p >= 17:
        assert i + 1 > p / log(p) and i > p / log(p) - 1
    if p > 17:
        assert i > p / log(p)                   # and x/log x is below it from 17 on
assert P[-1] / log(P[-1]) < 46 and N / log(N) < 46
assert abs(li(N) - 49.15) < 0.01 and abs(N / log(N) - 37.75) < 0.01
ALT = ("A staircase that rises by one at each prime, from 0 to 46 at x = 200. A smooth dashed curve, the logarithmic "
       "integral, runs a little above the steps and ends at 49. A dotted curve, x over log x, runs below them and "
       "ends at 38.")


@figure("t3-anpt-opening", size=(FULL * 0.9, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 200, 0, 50, xlabel="x", ylabel="", xticks=[50, 100, 150, 200], yticks=[10, 20, 30, 40, 50], over=5, zero="0")
    stair = [(0, 0)]
    for i, p in enumerate(P):
        stair += [(p, i), (p, i + 1)]
    c.curve(stair + [(N, len(P))], width=1.0)
    c.curve([(x, li(x)) for x in range(2, N + 1)], color="ink", dash="dashed", width=0.8)
    c.curve([(x / 4, x / 4 / log(x / 4)) for x in range(12, 4 * N + 1)], color="ink", dash="dotted", width=0.9)
    c.label((160, li(160)), r"\operatorname{li}(x)", pos="above left", size="footnotesize")
    c.label((170, 170 / log(170)), r"x/\log x", pos="below right", size="footnotesize")
    c.label((112, 29), r"\pi(x)", pos="below right", size="footnotesize", gap=6)
