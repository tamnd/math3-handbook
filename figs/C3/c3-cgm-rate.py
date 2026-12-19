"""C3, Chapter 12, fig:cgm-rate. (a) The rate sigma = (sqrt(kappa) - 1)/(sqrt(kappa) + 1) of the bound of CG and the
rate (kappa - 1)/(kappa + 1) of steepest descent against kappa from 1 to 10^4. (b) The steps that each bound needs
to bring the energy norm of the error below 1e-6 times the first: ((sqrt(kappa) + 1)/2) ln(2/eps) rounded up for CG,
and ln(1/eps)/ln((kappa + 1)/(kappa - 1)) rounded up for steepest descent. The program checks the values 80 and 691
at kappa = 100, and 733 and 69078 at kappa = 10^4."""

import math

from _c3 import pow10
from mhb.figlib import WIDE, figure
from mhb.figlib.geom import fmt

EPS = 1e-6


def sig(k):
    return (math.sqrt(k) - 1) / (math.sqrt(k) + 1)


def cg_steps(k):
    return math.ceil((math.sqrt(k) + 1) / 2 * math.log(2 / EPS))


def sd_steps(k):
    return math.ceil(math.log(1 / EPS) / math.log((k + 1) / (k - 1)))


assert abs(sig(100) - 9 / 11) < 1e-15
assert (cg_steps(100), sd_steps(100), cg_steps(1e4), sd_steps(1e4)) == (80, 691, 733, 69078)

LK = [i / 100 for i in range(1, 401)]

ALT = ("Two panels. (a) Two rising curves against kappa on a log scale from 1 to 10^4: the rate of steepest "
       "descent climbs close to 1 by kappa = 100, while the rate sigma of CG climbs more slowly and is 9/11 at "
       "kappa = 100. (b) The steps for 10^{-6} on a log scale: the steps of steepest descent grow like kappa and "
       "pass 6 times 10^4 at kappa = 10^4, while those of CG grow like the square root of kappa and reach 733.")


@figure("c3-cgm-rate", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def rate(a, b):
    xt = [0, 1, 2, 3, 4]
    a.axes(0, 4.1, 0, 1, xlabel="", ylabel="", xticks=xt, yticks=[0, 0.5, 1], xticklabels=[pow10(k) for k in xt],
           yticklabels=[fmt(y) for y in (0, 0.5, 1)], grid=True, over=0.2)
    a.polyline([(t, sig(10 ** t)) for t in LK], color="accent", width=1.1)
    a.polyline([(t, (10 ** t - 1) / (10 ** t + 1)) for t in LK], color="muted", width=1.0)
    a.label((2.6, sig(10 ** 2.6)), r"\sigma", pos="below right", size="footnotesize", color="accent")
    a.caption = r"the rates against $\kappa$"
    b.axes(0, 4.1, 0, 5, xlabel="", ylabel="", xticks=xt, yticks=[0, 1, 2, 3, 4, 5],
           xticklabels=[pow10(k) for k in xt], yticklabels=[pow10(k) for k in range(6)], grid=True, over=0.2)
    b.polyline([(t, math.log10(cg_steps(10 ** t))) for t in LK], color="accent", width=1.1)
    b.polyline([(t, math.log10(sd_steps(10 ** t))) for t in LK], color="muted", width=1.0)
    b.label((3, math.log10(cg_steps(1e3))), "CG", pos="below right", size="footnotesize", color="accent",
            math=False)
    b.label((2.2, math.log10(sd_steps(10 ** 2.2))), "steepest descent", pos="above left", size="footnotesize",
            color="muted", math=False)
    b.caption = r"steps for $10^{-6}$"
