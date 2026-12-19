"""C1, Chapter 1, fig:flp-spacing. The gap ulp(x) after x in double precision, on scales of powers.

Panel (a) shows ulp(x) for x from 1/4 to 16 with both axes in powers of 2: a staircase whose step doubles at each
power of 2. Panel (b) shows the whole range from the smallest subnormal number 2^-1074 to the largest number, both
axes in powers of 10: below 2^-1022 the gap is 2^-1074 for every number, above it the gap is about 2.2e-16 x. The
program computes ulp with math.nextafter and checks the formula ulp(x) = 2^(e-52) for x in [2^e, 2^(e+1)).
"""

import math

from _c1 import logaxes, pow10
from mhb.figlib import FULL, figure, style


def ulp(x):
    return math.nextafter(x, math.inf) - x


for e in range(-2, 4):
    for t in (1.0, 1.3, 1.999):
        assert ulp(t * 2.0 ** e) == 2.0 ** (e - 52)
assert ulp(5e-324) == 5e-324 and ulp(2.0 ** -1030) == 2.0 ** -1074 and ulp(2.0 ** -1022) == 2.0 ** -1074

# (a) the staircase in log2 units
STAIR = []
for e in range(-2, 4):
    STAIR.append([(e, e - 52), (e + 1, e - 52)])
# (b) the whole range in log10 units
L2 = math.log10(2)
SUBN = [(-1074 * L2, -1074 * L2), (-1022 * L2, -1074 * L2)]
NORM = [(e * L2, (e - 52) * L2) for e in range(-1022, 1024, 2)]
assert abs(NORM[-1][1] - math.log10(ulp(1.7e308))) < 0.4

ALT = ("Two plots. (a) The gap after x for x from 1/4 to 16, with both axes in powers of 2: a staircase with six flat "
       "steps, each step one power of 2 higher than the last. (b) The gap for the whole range of double precision, "
       "with both axes in powers of 10 from 10^-324 to 10^308: a flat piece at 2^-1074 for the subnormal numbers, then "
       "a straight line of slope 1 that ends near 10^292.")


@figure("c1-flp-spacing", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def spacing(a, b):
    a.axes(-2, 4, -54, -48, xlabel="x", ylabel=r"\operatorname{ulp}(x)", xticks=range(-2, 5),
           yticks=range(-54, -47), xticklabels=[f"2^{{{k}}}" for k in range(-2, 5)],
           yticklabels=[f"2^{{{k}}}" for k in range(-54, -47)], origin=(-2, -54), zero="", grid=True, over=0.3)
    for st in STAIR:
        a.segment(*st, color="accent", width=style.CURVE)
        a.point(st[0], color="accent", r=1.2)
        a.point(st[1], color="accent", hollow=True, r=1.2)
    a.caption = "near 1"
    logaxes(b, -330, 310, -345, 300, xlabel="x", ylabel=r"\operatorname{ulp}(x)", xticks=[-300, -150, 0, 150, 300],
            yticks=[-300, -150, 0, 150, 300], over=25)
    b.segment(*SUBN, color="accent", width=style.CURVE)
    b.polyline(NORM, color="ink", width=style.CURVE)
    b.label(SUBN[1], r"2^{-1074}", pos="right", size="footnotesize", color="accent", halo=True)
    b.caption = "the whole range"
